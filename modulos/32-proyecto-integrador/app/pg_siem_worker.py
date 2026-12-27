"""Candidato PostgreSQL 17. Worker independiente; sólo clúster de aula loopback."""
import argparse
import contextlib
import json
import ipaddress
import socket
import os
import re
import signal
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from .agent_client import private_read,AgentError
from .crypto import validate_keyring,write_private
from .db import Database
from .migrations import EXPECTED_PG
from .service import Service,Rechazo
from .siem_worker import work_locked,MAX_TENANTS
from .siem_metrics import Snapshot

LOGIN="lab32_worker_runtime"
OUTCOMES=("ok","failed","not_due","clock","busy")
TRANSIENT={"55P03","40001","40P01"} # lock timeout, serialization failure, deadlock
MAX_PARALLEL=8

def validate_connection_settings(info,role=LOGIN,compose=False):
    """No DSN arbitrario: una única instancia ficticia, puerto loopback de runbook 03."""
    required={"host","port","dbname","user","password"}
    if not required<=set(info) or set(info)-required-{"sslmode"}:
        raise ValueError("unsupported connection settings")
    host,port=("db","5432") if compose else ("127.0.0.1","55432")
    if (info["host"],info["port"],info["dbname"],info["user"])!=(host,port,"lab32",role):
        raise ValueError("only fixed lab endpoint")
    if not isinstance(info["password"],str) or len(info["password"])<20 or len(info["password"])>256:
        raise ValueError("invalid lab credential")
    if info.get("sslmode","prefer") not in ("prefer","require","disable"):
        raise ValueError("unsupported TLS setting")

PRIVATE_NETS=tuple(ipaddress.ip_network(x) for x in ("10.0.0.0/8","172.16.0.0/12","192.168.0.0/16"))

def compose_address():
    """Only one RFC1918 IPv4 address for the literal Compose service db."""
    addresses={x[4][0] for x in socket.getaddrinfo("db",5432,socket.AF_INET,socket.SOCK_STREAM)}
    if len(addresses)!=1:raise ValueError("ambiguous Compose address")
    addr=ipaddress.ip_address(addresses.pop())
    if not any(addr in net for net in PRIVATE_NETS):raise ValueError("not private Compose address")
    return str(addr)

def read_dsn(path,role=LOGIN,compose=False):
    from psycopg.conninfo import conninfo_to_dict,make_conninfo
    dsn=private_read(path,4096).decode("utf-8").strip()
    info=conninfo_to_dict(dsn)
    validate_connection_settings(info,role,compose)
    if compose and os.environ.get("LAB32_PRIVATE_COMPOSE")!="1":raise ValueError("isolated Compose profile required")
    # Pin the resolved IP; explicit hostaddr prevents PGHOSTADDR overriding the destination.
    return make_conninfo(**info,hostaddr=compose_address() if compose else "127.0.0.1")

class WorkerService:
    """No posee material de cifrado documental, backups, sesiones ni password."""
    now=Service.now
    audit=Service.audit
    ready=Service.ready
    def __init__(self,db,audit_key,clock=None):
        if db.dsn is None or not isinstance(audit_key,str) or not re.fullmatch(r"[a-f0-9]{64}",audit_key):
            raise ValueError("PG worker requires audit key only")
        self.db,self.keys,self.clock=db,{"audit":audit_key},clock or time.time

def load_audit(path):
    record=json.loads(private_read(path,1024))
    if not isinstance(record,dict) or set(record)!={"audit"} or not isinstance(record["audit"],str) or not re.fullmatch(r"[a-f0-9]{64}",record["audit"]):
        raise ValueError("invalid worker key file")
    return record["audit"]

def prepare_audit(source,dest):
    keys=validate_keyring(json.loads(private_read(source,32768)))
    write_private(dest,json.dumps({"audit":keys["audit"]},separators=(",",":")).encode())

def verify_role(c):
    """Comprobar rol efectivo y sesión; bloquear roles de API, seed y dueño."""
    r=c.one("""SELECT current_user AS effective,session_user AS login,
       rolsuper,rolbypassrls,rolcreaterole,rolcreatedb,rolreplication,
       pg_has_role(current_user,'lab32_worker','USAGE') AS worker,
       pg_has_role(current_user,'lab32_app','MEMBER') AS app,
       pg_has_role(current_user,'lab32_owner','MEMBER') AS owner,
       pg_has_role(current_user,'lab32_seed','MEMBER') AS seed,
       EXISTS(SELECT 1 FROM pg_catalog.pg_roles r WHERE r.rolname NOT IN (current_user,'lab32_worker') AND pg_has_role(current_user,r.oid,'MEMBER')) AS extra
       FROM pg_catalog.pg_roles WHERE rolname=current_user""")
    if not r or r["effective"]!=LOGIN or r["login"]!=LOGIN or not r["worker"] or any(r[k] for k in ("rolsuper","rolbypassrls","rolcreaterole","rolcreatedb","rolreplication","app","owner","seed","extra")):
        raise ValueError("unsafe worker role")
    # Direct privileges can exist without role membership. Avoid accidental broad grants.
    perms=c.one("""SELECT
       has_any_column_privilege(current_user,'lab32.users','SELECT') AS users,
       has_any_column_privilege(current_user,'lab32.sessions','SELECT') AS sessions,
       has_any_column_privilege(current_user,'lab32.versions','SELECT,INSERT,UPDATE') AS documents,
       has_any_column_privilege(current_user,'lab32.docs','SELECT,INSERT,UPDATE') AS doc_metadata,
       has_any_column_privilege(current_user,'lab32.mfa_active','SELECT,INSERT,UPDATE') AS mfa,
       has_any_column_privilege(current_user,'lab32.intents','SELECT,INSERT,UPDATE') AS intents,
       has_table_privilege(current_user,'lab32.users','INSERT,UPDATE,DELETE,TRUNCATE') AS user_writes,
       has_table_privilege(current_user,'lab32.system_state','UPDATE,DELETE,TRUNCATE') AS gate_writes,
       has_column_privilege(current_user,'lab32.soc_incidents','workflow','UPDATE') AS workflow,
       has_column_privilege(current_user,'lab32.agent_credentials','token_hash','SELECT') AS tokens,
       has_table_privilege(current_user,'lab32.siem_queue','INSERT') AS enqueue""")
    if any(perms.values()):raise ValueError("excess worker permissions")
    versions=tuple(r["version"] for r in c.all("SELECT version FROM schema_migrations ORDER BY version"))
    if versions!=EXPECTED_PG:raise ValueError("PG schema v9 required")

def step(s,t,monotonic=time.monotonic):
    """Transaction-level nonblocking claim compatible with API and manual ticks."""
    with s.db.tx(True) as c:
        verify_role(c)
        s.ready(c)
        c.tenant(t)
        if not c.one("SELECT id FROM tenants WHERE id=?",(t,)):raise ValueError("unknown tenant")
        claim=c.one("SELECT pg_try_advisory_xact_lock(hashtextextended(?,0)) AS acquired",("tenant:"+t,))
        if claim["acquired"] is not True:return {"state":"busy"}
        # Same key as Connection.tenant(write=True). No competing writers for this tenant.
        return work_locked(s,c,t,monotonic)

def result_for(s,t):
    try:return step(s,t)
    except Exception as exc:
        # Transaction has rolled back, no fake success. Connection failure/privilege error
        # is not a transient contention result and stops the process.
        if getattr(exc,"sqlstate",None) in TRANSIENT:return {"state":"busy"}
        raise

def cycle(s,parallel=4,stop=None):
    if type(parallel) is not int or not 1<=parallel<=MAX_PARALLEL:raise ValueError("parallel range")
    with s.db.tx() as c:
        verify_role(c);s.ready(c)
        tenants=[r["id"] for r in c.all("SELECT id FROM tenants ORDER BY id LIMIT 101")]
    if len(tenants)>MAX_TENANTS:raise ValueError("tenant cap")
    counts={k:0 for k in OUTCOMES};counts.update(events=0,opened=0)
    def finish(result):
        counts[result["state"]]+=1
        if result["state"]=="ok":
            counts["events"]+=result["index"]["events"]
            counts["opened"]+=result["index"]["opened"]+result["soc"]["opened"]
    # Bounded submissions. Other tenants may progress even while one is busy.
    with ThreadPoolExecutor(max_workers=parallel) as pool:
        for i in range(0,len(tenants),parallel):
            if stop is not None and stop.is_set():break
            futures=[pool.submit(result_for,s,t) for t in tenants[i:i+parallel]]
            for f in futures:finish(f.result())
    return counts

def serve(s,stop,emit,parallel=4,once=False,snapshot=None,poll=1.0):
    if not 0.1<=poll<=10:raise ValueError("poll range")
    n=0
    while not stop.is_set():
        result=cycle(s,parallel,stop);n+=1
        if snapshot:snapshot.record(result)
        if once or n==1 or n%60==0 or any(result[k] for k in ("events","failed","opened","clock","busy")):
            emit(result)
        if once:break
        stop.wait(poll)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--authorized-isolated-linux-vm",action="store_true")
    p.add_argument("--dsn-file",type=Path,required=True)
    p.add_argument("--audit-key-file",type=Path,required=True)
    p.add_argument("--metrics-dir",type=Path)
    p.add_argument("--compose-isolated",action="store_true",help="only explicit internal staging network")
    p.add_argument("--pool-size",type=int,choices=range(1,9),help="pool opcional acotado, al menos igual a parallel")
    p.add_argument("--parallel",type=int,choices=range(1,MAX_PARALLEL+1),default=4)
    m=p.add_mutually_exclusive_group(required=True)
    m.add_argument("--once",action="store_true");m.add_argument("--continuous",action="store_true")
    a=p.parse_args()
    if os.getuid()==0 or not a.authorized_isolated_linux_vm:p.error("VM aislada propia, no root")
    stop=threading.Event()
    for sig in (signal.SIGTERM,signal.SIGINT):signal.signal(sig,lambda *_:stop.set())
    try:
        dsn=read_dsn(a.dsn_file,compose=a.compose_isolated)
        with contextlib.ExitStack() as stack:
            if a.pool_size is not None:
                if a.pool_size<a.parallel:raise ValueError("pool smaller than dispatcher")
                from .db_pool import PooledDatabase
                db=stack.enter_context(PooledDatabase(dsn,a.pool_size))
            else:db=Database(dsn=dsn)
            svc=WorkerService(db,load_audit(a.audit_key_file))
            snapshot=stack.enter_context(Snapshot.open(a.metrics_dir))
            serve(svc,stop,lambda result:print(json.dumps(result,sort_keys=True),flush=True),a.parallel,a.once,snapshot)
        return 0
    except Exception:
        # Driver errors can contain DSN details; report fixed error, not traceback.
        print("HOLD_PG_SIEM_WORKER: revisar rol, esquema, gate, dependencia y almacenamiento",flush=True)
        return 1

if __name__=="__main__":raise SystemExit(main())
