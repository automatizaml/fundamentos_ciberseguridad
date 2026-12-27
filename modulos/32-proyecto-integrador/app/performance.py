"""Carga controlada LAB32: servicios directos, reloj lógico, dos organizaciones.

Nunca apunta a una URL ingresada por el usuario. El perfil PG se ejecuta
exclusivamente desde el orquestador staging sobre un fixture nuevo. No es un
generador de tráfico externo ni mide una red, TLS o SLA.
"""
import argparse
import contextlib
import json
import math
import statistics
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from .assets import Assets
from .cli import setup,credentials_path
from .crypto import validate_keyring
from .db import Database
from .service import Service
from .config import Policy
from .siem import Siem,validated_event,QUEUE_LIMIT,EVENT_LIMIT,TICK_BATCHES
from .siem_model import scenario
from .siem_worker import cycle as sqlite_cycle
from .pg_siem_worker import WorkerService,verify_role,cycle as pg_cycle
from .agent_client import private_read

TENANTS=("lab-a","lab-b")
PROFILES={"smoke":(2,4),"medium":(8,32),"standard":(12,48)}
MODES=("direct","pool","sqlite")

def require(ok,code):
    if not ok:raise RuntimeError(code)

def plan(profile):
    if profile not in PROFILES:raise ValueError("profile")
    agents,waves=PROFILES[profile]
    if agents*4>QUEUE_LIMIT or agents*waves*3>EVENT_LIMIT:raise ValueError("fixture exceeds quotas")
    return agents,waves

def percentile(values,p):
    if not values or not 0<p<=1:raise ValueError("percentile")
    return sorted(values)[math.ceil(len(values)*p)-1]

def summary(samples):
    return {k:round(v,3) for k,v in (("p50_ms",statistics.median(samples)),("p95_ms",percentile(samples,.95)),("p99_ms",percentile(samples,.99)),("max_ms",max(samples)))}

def counts(db,t):
    with db.tx() as c:
        c.tenant(t)
        out={table:c.one(f"SELECT count(*) n FROM {table} WHERE tenant=?",(t,))["n"]
                for table in ("assets","siem_queue","siem_events","siem_runtime","soc_incidents")}
        if c.pg:out["siem_event_keys"]=c.one("SELECT count(*) n FROM siem_event_keys WHERE tenant=?",(t,))["n"]
        return out

def run(db,worker_db,keys,creds,profile="standard",mode="direct"):
    agents_n,waves=plan(profile)
    require(mode in MODES and ((mode=="sqlite")== (db.dsn is None)),"BACKEND")
    # Every wave advances a logical 5s clock. Real durations are perf_counter().
    now=[int(time.time())-1200]
    s=Service(db,keys,clock=lambda:now[0],policy=Policy(session_seconds=1800));siem=Siem(s)
    with db.tx() as c:
        s.ready(c)
        require(tuple(r["id"] for r in c.all("SELECT id FROM tenants ORDER BY id"))==TENANTS,"TENANTS")
        if c.pg:require(c.one("SELECT current_user AS role")["role"]=="lab32_runtime","API_ROLE")
    if mode=="sqlite":
        wk=s
        cycle=lambda:sqlite_cycle(wk)
    else:
        wk=WorkerService(worker_db,keys["audit"],clock=lambda:now[0])
        with worker_db.tx() as c:verify_role(c);wk.ready(c)
        cycle=lambda:pg_cycle(wk,parallel=2)
    for t in TENANTS:require(not any(counts(db,t).values()),"FRESH_FIXTURE")
    tokens={};assets={};all_agents=[]
    for t in TENANTS:
        user=next(x for x in creds if x["login"]==t+"-manager")
        tokens[t]=s.login(user["login"],user["password"])["access_token"]
        assets[t]=[Assets(s).create(tokens[t],f"perf-fixture-{i+1}") for i in range(agents_n)]
        all_agents.extend(x["agent_token"] for x in assets[t])
    latencies=[];drain_times=[];ingest=0.0;drain=0.0;processed=0;replays=0;peak=0
    started=time.perf_counter()
    with ThreadPoolExecutor(max_workers=4) as executor:
        for seq in range(1,waves+1):
            body=scenario(seq,now[0],"normal")
            def send(token):
                before=time.perf_counter()
                result=siem.ingest(token,body)
                require(result["sequence"]==seq and not result["duplicate"],"ACK")
                return (time.perf_counter()-before)*1000
            before=time.perf_counter()
            latencies.extend(executor.map(send,all_agents))
            ingest+=time.perf_counter()-before
            # Replaying last accepted batch verifies idempotency without artificially raising new event count.
            if seq%4==0 or seq==waves:
                for token in all_agents:
                    require(siem.ingest(token,body)["duplicate"],"REPLAY");replays+=1
                n=max(counts(db,t)["siem_queue"] for t in TENANTS)
                peak=max(peak,n);require(n<=QUEUE_LIMIT,"QUEUE_CAP")
                before=time.perf_counter();steps=0
                # The worker's own schedule and TICK_BATCHES stay intact.
                while True:
                    now[0]+=10
                    mark=time.perf_counter()
                    result=cycle()
                    drain_times.append((time.perf_counter()-mark)*1000);steps+=1
                    require(not result["failed"] and not result["clock"],"WORKER")
                    processed+=result["events"]
                    if all(counts(db,t)["siem_queue"]==0 for t in TENANTS):break
                    require(steps<=2+(agents_n*4+TICK_BATCHES-1)//TICK_BATCHES,"DRAIN_BOUND")
                drain+=time.perf_counter()-before
            now[0]+=5
    batches=len(all_agents)*waves;expected=batches*3
    require(processed==expected,"PROCESSED_COUNT")
    verified=0;queries=[]
    # No result includes IDs or tokens. Verify all retained event tags and per-tenant cardinalities.
    for t in TENANTS:
        n=counts(db,t)
        require(n["siem_queue"]==0 and n["siem_events"]==agents_n*waves*3 and n["assets"]==agents_n,"TENANT_ORACLE")
        if mode!="sqlite":require(n["siem_event_keys"]==n["siem_events"],"GLOBAL_KEYS")
        with db.tx() as c:
            c.tenant(t)
            if c.pg:require(c.one("SELECT count(*) n FROM siem_events WHERE tenant<>?",(t,))["n"]==0,"RLS")
            for row in c.all("SELECT * FROM siem_events WHERE tenant=?",(t,)):
                validated_event(s,t,row);verified+=1
        for asset in assets[t][:4]:
            before=time.perf_counter()
            # Overview uses verified SOC and retained counts; timing intentionally includes service authorization.
            require(siem.overview(tokens[t])["retained"]==n["siem_events"],"OVERVIEW")
            queries.append((time.perf_counter()-before)*1000)
    require(verified==expected,"HMAC_COUNT")
    for token in tokens.values():s.logout(token)
    out={"scope":"direct_service_synthetic_clock_no_tls","mode":mode,"profile":profile,"tenants":2,
         "assets":len(all_agents),"workers_ingest":4,"logical_waves":waves,"batches":batches,"indexed_rows":processed,
         "verified_rows":verified,"replayed_batches":replays,"pending":0,"peak_queue_per_tenant":peak,
         "ingest_seconds":round(ingest,4),"drain_seconds":round(drain,4),"elapsed_seconds":round(time.perf_counter()-started,4),
         "ack_per_s":round(batches/max(ingest,1e-9),2),"rows_per_drain_s":round(expected/max(drain,1e-9),2),
         "ack_latency":summary(latencies),"worker_cycle_latency":summary(drain_times),"overview_latency":summary(queries),
         "sql_rls_checked":mode!="sqlite"}
    if mode=="pool":out["pool_api"]=db.stats();out["pool_worker"]=worker_db.stats()
    return out

def pool_contract(dsn):
    from .db_pool import PooledDatabase,DatabaseUnavailable
    with PooledDatabase(dsn,1,timeout=.25) as db:
        with db.tx() as c:
            pid=c.one("SELECT pg_backend_pid() AS n")["n"]
            c.execute("SELECT set_config('lab32.tenant',?,false)",("lab-a",))
            c.execute("SELECT pg_advisory_lock(hashtextextended(?,0))",("lab32-pool-fixture",))
            try:
                with db.tx():raise RuntimeError("POOL_OVER_CAP")
            except DatabaseUnavailable:pass
            else:raise RuntimeError("POOL_WAIT_CONTRACT")
        with db.tx() as c:
            require(c.one("SELECT pg_backend_pid() AS n")["n"]==pid,"SESSION_NOT_REUSED")
            require(c.one("SELECT coalesce(current_setting('lab32.tenant',true),'') AS v")["v"]=="","TENANT_LEAK")
            require(c.one("SELECT count(*) n FROM pg_locks WHERE locktype='advisory' AND pid=pg_backend_pid()")["n"]==0,"SESSION_LOCK_LEAK")
            require(c.one("SELECT current_setting('statement_timeout') AS v")["v"]=="5s","TIMEOUT_RESET")
            require(c.one("SELECT current_user AS u")["u"]=="lab32_runtime","ROLE_RESET")
        try:
            with db.tx() as c:
                c.tenant("lab-a")
                raise ValueError("fixture rollback")
        except ValueError:pass
        with db.tx() as c:require(c.one("SELECT coalesce(current_setting('lab32.tenant',true),'') AS v")["v"]=="","ROLLBACK_LEAK")
        return {"single_backend_reused":True,"tenant_reset":True,"advisory_unlock":True,"timeout_reset":True,"saturation_rejected":True,"rollback_reset":True}

def pg_fixture(root,profile,mode):
    from .pg_siem_worker import read_dsn,load_audit
    from .db_pool import PooledDatabase
    from importlib.metadata import version
    api_dsn=read_dsn(root/"api-host.dsn","lab32_runtime");worker_dsn=read_dsn(root/"worker-host.dsn")
    keys=validate_keyring(json.loads(private_read(root/"instance/keys.json",32768)))
    creds=json.loads(private_read(credentials_path(root/"instance"),32768))
    require(load_audit(root/"worker-audit.json")==keys["audit"],"AUDIT_KEY")
    with contextlib.ExitStack() as stack:
        if mode=="pool":
            contract=pool_contract(api_dsn)
            db=stack.enter_context(PooledDatabase(api_dsn,4))
            worker=stack.enter_context(PooledDatabase(worker_dsn,2))
        elif mode=="direct":
            contract=None;db=Database(dsn=api_dsn);worker=Database(dsn=worker_dsn)
        else:raise ValueError("mode")
        result=run(db,worker,keys,creds,profile,mode)
        result.update(driver=version("psycopg"),pool_version=version("psycopg_pool"),pool_contract=contract)
        return result

def local(profile):
    with tempfile.TemporaryDirectory(prefix="lab32-perf-") as parent:
        root=Path(parent)/"instance";setup(root)
        db=Database(sqlite_path=root/"lab.db")
        keys=validate_keyring(json.loads(private_read(root/"keys.json",32768)))
        creds=json.loads(private_read(credentials_path(root),32768))
        return run(db,db,keys,creds,profile,"sqlite")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--profile",choices=PROFILES,default="smoke")
    a=p.parse_args()
    try:print(json.dumps(local(a.profile),sort_keys=True));return 0
    except Exception as exc:print("HOLD_PERFORMANCE: "+type(exc).__name__,flush=True);return 1
if __name__=="__main__":raise SystemExit(main())
