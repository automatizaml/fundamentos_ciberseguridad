"""Aceptación real en dos backends, con worker separado y roles PG no privilegiados."""
import json
import os
import tempfile
from pathlib import Path

from .agent_client import private_read
from .archive_acceptance import exact
from .archive_tiers import require
from .cli import setup,credentials_path
from .crypto import validate_keyring
from .db import Database
from .history import History,drain,scrub
from .history_schema import install_sqlite,TENANTS
from .history_store import prepare_storage,load_storage
from .performance import run
from .pg_siem_worker import WorkerService,read_dsn,load_audit,verify_role
from .service import Service
from .siem import tick_tenant

def prove(root,db,worker_db,keys,creds,mode):
    perf=run(db,worker_db,keys,creds,"smoke",mode)
    store,key=load_storage(root)
    s=Service(db,keys);w=s if mode=="sqlite" else WorkerService(worker_db,keys["audit"])
    if mode!="sqlite":
        with w.db.tx() as c:verify_role(c)
    h=History(s,store,key);expected={};tokens={};total=0
    for t in TENANTS:
        u=next(x for x in creds if x["login"]==t+"-manager")
        tokens[t]=s.login(u["login"],u["password"])["access_token"]
        expected[t]=exact(s,t)
        require(len(expected[t])==24,"HOT_COUNT")
        h.configure(tokens[t],0,900,128)
        with w.db.tx(True) as c:
            w.ready(c);c.tenant(t,True)
            require(tick_tenant(w,c,t)["pruned"]==24,"CAPTURE")
        require(not exact(s,t),"HOT_EMPTY")
        require(h.status(tokens[t])["pending"]==24,"OUTBOX_PENDING")
        require(len(h.search(tokens[t],limit=50)["events"])==24,"PENDING_SEARCH")
        # Simulated disk publication failure after claim; actual store used for recovery.
        def interrupt(phase):
            if phase=="published":raise RuntimeError("FIXTURE_STOP")
        try:drain(w,t,store,key,hook=interrupt)
        except RuntimeError as exc:require(str(exc)=="FIXTURE_STOP","FAILURE")
        else:raise ValueError("FAULT_NOT_INJECTED")
        require(h.status(tokens[t])["pending"]==24,"RECOVERY_PENDING")
        require(drain(w,t,store,key)["rows"]==24,"COMMIT_COUNT")
        require(drain(w,t,store,key)["rows"]==0,"REPLAY_EMPTY")
        actual=h.search(tokens[t],limit=50)["events"]
        require([{k:v for k,v in r.items() if k not in ("integrity","tier")} for r in reversed(actual)]==
                [{k:v for k,v in r.items() if k not in ("tenant","tag")} for r in expected[t]],"EXACT_ROWS")
        require(scrub(w,t,store,key)["verified_archived"]==24,"SCRUB")
        total+=24
    if mode!="sqlite":
        for backend in (db,worker_db):
            with backend.tx() as c:
                for table in ("history_policy","history_batch","history_outbox","history_index"):
                    require(c.one("SELECT count(*) n FROM "+table)["n"]==0,"RLS_UNSCOPED")
                c.tenant("lab-a")
                for table in ("history_policy","history_batch","history_outbox","history_index"):
                    require(c.one("SELECT count(*) n FROM "+table+" WHERE tenant='lab-b'")["n"]==0,"RLS_CROSS")
        with db.tx() as c:
            require(not c.one("SELECT has_table_privilege(current_user,'lab32.history_outbox','DELETE') AS allowed")["allowed"],"API_DELETE")
            require(not c.one("SELECT has_table_privilege(current_user,'lab32.history_batch','INSERT') AS allowed")["allowed"],"API_BATCH")
    return {"backend":mode,"rows_exact":total,"pending_search":True,"recovery_after_publish":True,
            "scrub_verified":total,"hot_pruned":total,"tenant_rls_checked":mode!="sqlite","fixture_ingested":perf["processed_events"] if "processed_events" in perf else total}

def sqlite_fixture():
    with tempfile.TemporaryDirectory(prefix="history-e2e-") as parent:
        root=Path(parent)/"instance";setup(root)
        db=Database(sqlite_path=root/"lab.db");install_sqlite(db);prepare_storage(root)
        keys=validate_keyring(json.loads(private_read(root/"keys.json",32768)))
        creds=json.loads(private_read(credentials_path(root),32768))
        return prove(root,db,db,keys,creds,"sqlite")

def pg_fixture(stage):
    root=stage/"instance"
    db=Database(dsn=read_dsn(stage/"api-host.dsn","lab32_runtime"))
    wk=Database(dsn=read_dsn(stage/"worker-host.dsn"))
    keys=validate_keyring(json.loads(private_read(root/"keys.json",32768)))
    require(keys["audit"]==load_audit(stage/"worker-audit.json"),"AUDIT_KEY")
    creds=json.loads(private_read(credentials_path(root),32768))
    return prove(root,db,wk,keys,creds,"direct")

def main():
    import argparse,sys
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--authorized-disposable-linux-vm",action="store_true");a=p.parse_args()
    if not a.authorized_disposable_linux_vm or not sys.platform.startswith("linux") or os.getuid()==0:p.error("fixture Linux aislado, no root")
    try:print(json.dumps(sqlite_fixture(),sort_keys=True));return 0
    except Exception as e:print("HOLD_HISTORY_ACCEPTANCE: "+type(e).__name__);return 1

if __name__=="__main__":raise SystemExit(main())
