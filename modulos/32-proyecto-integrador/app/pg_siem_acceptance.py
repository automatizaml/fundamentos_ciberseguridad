"""Aceptación PG real opt-in: solamente instancia LAB32 nueva y descartable.
Crea dos activos sintéticos, no limpia ni altera fixtures existentes. No imprimir claves.
"""
import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .agent_client import private_read
from .assets import Assets
from .crypto import validate_keyring
from .db import Database
from .migrations import assert_schema
from .pg_siem_worker import WorkerService,read_dsn,load_audit,step,cycle,verify_role
from .service import Service
from .siem import Siem,validated_event
from .siem_model import scenario

TENANTS=("lab-a","lab-b")
def ensure(ok,why):
    if not ok:raise RuntimeError(why)

def counts(db,t):
    with db.tx() as c:
        c.tenant(t)
        return tuple(c.one(f"SELECT count(*) n FROM {table} WHERE tenant=?",(t,))["n"]
                     for table in ("assets","siem_queue","siem_events","siem_event_keys","siem_runtime","soc_incidents"))

def run(api_db,worker_db,keys,creds,worker_dsn_file,worker_key_file,batches=32):
    if type(batches) is not int or not 1<=batches<=64:raise ValueError("batches range")
    now=[int(time.time())-5*batches]
    s=Service(api_db,keys,clock=lambda:now[0]);siem=Siem(s)
    wk=WorkerService(worker_db,keys["audit"],clock=lambda:now[0])
    with api_db.tx() as c:
        assert_schema(c);s.ready(c)
        ensure(c.one("SELECT current_user AS login")["login"]=="lab32_runtime","wrong API role")
        ensure(tuple(r["id"] for r in c.all("SELECT id FROM tenants ORDER BY id"))==TENANTS,"fixture tenants required")
    with worker_db.tx() as c:verify_role(c);wk.ready(c)
    agents=[]
    # Strict precondition before creating anything.
    for t in TENANTS:ensure(counts(api_db,t)==(0,0,0,0,0,0),"fresh fixture required")
    tokens={}
    for t in TENANTS:
        user=next(x for x in creds if x["login"]==t+"-manager")
        access=s.login(user["login"],user["password"])["access_token"];tokens[t]=access
        agents.append(Assets(s).create(access,"pg-acceptance-fixture")["agent_token"])
    start=time.perf_counter()
    for seq in range(1,batches+1):
        for agent in agents:siem.ingest(agent,scenario(seq,now[0],"auth_burst" if seq==batches else "normal"))
        now[0]+=5
    ingest=time.perf_counter()-start
    # Worker B must progress while API holds tenant A lock; competing A must not work.
    with api_db.tx(True) as c:
        c.tenant("lab-a",True)
        ensure(step(wk,"lab-a")["state"]=="busy","shared lock not enforced")
        ensure(step(wk,"lab-b")["state"]=="ok","cross-tenant progress failed")
    ensure(counts(api_db,"lab-a")[1:5]==(batches,0,0,0),"tenant A changed while held")
    # Real process death inside the shared savepoint; PostgreSQL must undo writes.
    code="""import os,sys
from pathlib import Path
from unittest.mock import patch
from app.db import Database
from app.pg_siem_worker import WorkerService,read_dsn,load_audit,step
s=WorkerService(Database(dsn=read_dsn(Path(sys.argv[1]))),load_audit(Path(sys.argv[2])),clock=lambda:int(sys.argv[3]))
with patch('app.siem_worker.sweep_tenant',side_effect=lambda *_:os._exit(42)):
    step(s,'lab-a')
"""
    proc=subprocess.run([sys.executable,"-c",code,str(worker_dsn_file),str(worker_key_file),str(now[0])],
                        capture_output=True,timeout=30)
    ensure(proc.returncode==42,"crash injection not reached")
    ensure(counts(api_db,"lab-a")[1:5]==(batches,0,0,0),"crash left partial work")
    # Wait briefly for server to observe the dead client, then race a real claim.
    deadline=time.monotonic()+5
    while True:
        with ThreadPoolExecutor(max_workers=4) as pool:results=list(pool.map(lambda _:step(wk,"lab-a"),range(4)))
        states=[r["state"] for r in results]
        if "ok" in states:break
        ensure(time.monotonic()<deadline and all(x=="busy" for x in states),"recovery claim failed")
        time.sleep(0.1)
    ensure(states.count("ok")==1 and all(x in {"ok","busy","not_due"} for x in states),"duplicate claim")
    start=time.perf_counter();rounds=0
    for _ in range(2+(batches+7)//8):
        now[0]+=2;report=cycle(wk,parallel=2);rounds+=1
        ensure(not report["failed"] and not report["clock"],"worker failed")
        if all(counts(api_db,t)[1]==0 for t in TENANTS):break
    tail=time.perf_counter()-start;expected=3*batches+1
    for t in TENANTS:
        n,q,e,k,r,cases=counts(api_db,t)
        ensure((n,q,e,k,r)==(1,0,expected,expected,1) and cases>0,"event/SOC oracle mismatch")
        with api_db.tx() as c:
            c.tenant(t)
            for row in c.all("SELECT * FROM siem_events WHERE tenant=?",(t,)):validated_event(s,t,row)
        # API authenticated overview also checks evidence MACs.
        ensure(siem.overview(tokens[t])["retained"]==expected,"overview mismatch")
    return {"scope":"pg17_disposable_fixture_direct_service_no_tls","tenants":2,"batches":batches*2,
            "indexed_rows":expected*2,"pending":0,"crash_recovered":True,"single_claim":True,
            "parallel_isolation":True,"ingest_seconds":round(ingest,4),"tail_rounds":rounds,"tail_seconds":round(tail,4)}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--authorized-disposable-linux-vm",action="store_true")
    p.add_argument("--api-dsn-file",type=Path,required=True);p.add_argument("--worker-dsn-file",type=Path,required=True)
    p.add_argument("--key-file",type=Path,required=True);p.add_argument("--worker-key-file",type=Path,required=True)
    p.add_argument("--credentials-file",type=Path,required=True)
    p.add_argument("--batches-per-tenant",type=int,choices=range(1,65),default=32)
    a=p.parse_args()
    if os.getuid()==0 or not a.authorized_disposable_linux_vm:p.error("sólo VM descartable no root autorizada")
    try:
        keys=validate_keyring(json.loads(private_read(a.key_file,32768)))
        ensure(load_audit(a.worker_key_file)==keys["audit"],"audit key mismatch")
        creds=json.loads(private_read(a.credentials_file,32768))
        api=Database(dsn=read_dsn(a.api_dsn_file,"lab32_runtime"));worker=Database(dsn=read_dsn(a.worker_dsn_file))
        print(json.dumps(run(api,worker,keys,creds,a.worker_dsn_file,a.worker_key_file,a.batches_per_tenant),sort_keys=True));return 0
    except Exception:
        print("HOLD_PG_ACCEPTANCE: dependencia, fixture, contrato o almacenamiento; preservar base privada",flush=True);return 1
if __name__=="__main__":raise SystemExit(main())
