"""Worker histórico opcional. Sólo una instancia de laboratorio aislada."""
import argparse
import json
import os
import signal
import stat
import threading
from pathlib import Path
from .agent_client import private_read
from .crypto import validate_keyring
from .db import Database
from .history import drain,scrub
from .history_schema import TENANTS,install_sqlite,present
from .history_store import prepare_storage,load_storage
from .log_reader import private_dir
from .migrations import assert_schema
from .service import Service

def cycle(s,store,key,stop):
    result={}
    for t in TENANTS:
        if stop.is_set():break
        result[t]=drain(s,t,store,key)
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("operation",choices=("initialize","once","continuous","scrub"))
    source=p.add_mutually_exclusive_group(required=True)
    source.add_argument("--dir",type=Path)
    source.add_argument("--pg-stage",type=Path)
    p.add_argument("--authorized-disposable-linux-vm",action="store_true")
    a=p.parse_args()
    if os.getuid()==0 or not a.authorized_disposable_linux_vm:p.error("VM aislada autorizada, usuario sin privilegios")
    if a.pg_stage and a.operation=="initialize":p.error("PG: instalación y aceptación explícita con staging history")
    stop=threading.Event()
    for sig in (signal.SIGINT,signal.SIGTERM):signal.signal(sig,lambda *_:stop.set())
    try:
        if a.pg_stage:
            from .pg_siem_worker import WorkerService,read_dsn,load_audit,verify_role
            root=a.pg_stage/"instance"
            s=WorkerService(Database(dsn=read_dsn(a.pg_stage/"worker-host.dsn")),load_audit(a.pg_stage/"worker-audit.json"))
            with s.db.tx() as c:verify_role(c)
        else:
            root=a.dir
            with private_dir(root):
                dbpath=root/"lab.db";st=dbpath.lstat()
                if not stat.S_ISREG(st.st_mode) or st.st_uid!=os.getuid() or st.st_mode&0o077 or st.st_nlink!=1:raise ValueError("private DB")
                s=Service(Database(sqlite_path=dbpath),validate_keyring(json.loads(private_read(root/"keys.json",32768))))
        with s.db.tx() as c:
            assert_schema(c);s.ready(c);installed=present(c)
        if a.operation=="initialize":
            if installed:raise ValueError("already installed")
            prepare_storage(root);print(json.dumps(install_sqlite(s.db)));return 0
        if not installed:raise ValueError("extension absent")
        store,key=load_storage(root,write=a.operation!="scrub")
        if a.operation=="scrub":
            print(json.dumps({t:scrub(s,t,store,key) for t in TENANTS},sort_keys=True));return 0
        while not stop.is_set():
            print(json.dumps(cycle(s,store,key,stop),sort_keys=True),flush=True)
            if a.operation=="once":break
            stop.wait(2)
        return 0
    except Exception:
        print("HOLD_HISTORY: instancia, integridad, permisos, capacidad o almacenamiento; no eliminar objetos ni outbox",flush=True)
        return 1
if __name__=="__main__":raise SystemExit(main())
