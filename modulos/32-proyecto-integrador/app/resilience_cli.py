"""Operador offline, instancia propia SQLite sintética. No modificación de S3 ni promoción."""
import argparse
import json
import os
import stat
import time
from pathlib import Path
from .agent_client import private_read
from .archive_tiers import require
from .backup import ledger_export
from .crypto import validate_keyring,write_private
from .custody_backup import create_bundle,restore_bundle
from .db import Database
from .history import scrub
from .history_keys import Schedule,advance_sqlite
from .history_kms import RemoteSchedule
from .history_schema import TENANTS
from .history_store import load_storage
from .log_reader import private_dir
from .resilience import report,parse,compare,MAX_REPORT
from .service import Service

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("operation",choices=("rotate","resume","report","compare","drill"))
    p.add_argument("--dir",type=Path,required=True)
    p.add_argument("--dest",type=Path);p.add_argument("--previous",type=Path);p.add_argument("--anchor")
    p.add_argument("--expected",type=int);p.add_argument("--tenant",choices=TENANTS)
    p.add_argument("--authorized-disposable-linux-vm",action="store_true")
    p.add_argument("--offline-api-and-workers-stopped",action="store_true")
    a=p.parse_args()
    if os.getuid()==0 or not a.authorized_disposable_linux_vm:p.error("VM propia aislada, no root")
    try:
        root=a.dir
        with private_dir(root):
            keys=validate_keyring(json.loads(private_read(root/"keys.json",32768)))
            path=root/"lab.db";st=path.lstat()
            require(stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and not st.st_mode&0o077 and st.st_nlink==1,"PRIVATE_DB")
            db=Database(sqlite_path=path)
            svc=Service(db,keys);store,key=load_storage(root)
            if a.operation in ("rotate","resume"):
                require(not isinstance(key,RemoteSchedule),"KMS_ROTATE_NOT_IMPLEMENTED")
                require(a.offline_api_and_workers_stopped and a.expected is not None,"OFFLINE_REQUIRED")
                # Resume only the single staged successor; scrub the current DB generation.
                if a.operation=="resume":
                    require(isinstance(key,Schedule) and key.generation==a.expected+1,"RESUME_NEXT")
                    prev=key.values[:-1];current=Schedule(prev) if a.expected else prev[0]
                else:current=key
                for t in TENANTS:scrub(svc,t,store,current)
                new=advance_sqlite(db,root,keys["audit"],[*keys["data"].values(),keys["backup"],keys["ledger"],keys["limiter"]],
                                   a.expected,a.operation=="resume")
                result={"generation":new.generation,"anchor":new.anchor,"restart_required":True}
            elif a.operation=="drill":
                require(a.offline_api_and_workers_stopped and a.dest is not None,"DRILL_ARGS")
                a.dest.mkdir(mode=0o700,exist_ok=False);start=time.monotonic()
                b=create_bundle(db,keys,key,store,a.dest/"bundle")
                capture=time.monotonic()
                ledger=ledger_export(db,keys)
                # Restore reads only bundle/keys/ledger, not original DB or stores.
                r=restore_bundle(a.dest/"bundle",a.dest/"candidate",b["anchor"],ledger,keys,key)
                finish=time.monotonic()
                require(b["counts"]==r["counts"] and b["hot"]==r["hot"],"DRILL_COUNTS")
                result={"state":r["state"],"capture_seconds":round(capture-start,6),
                        "restore_validation_seconds":round(finish-capture,6),"rows_lost_in_frozen_fixture":0,
                        "hot":r["hot"],"counts":r["counts"],"anchor":b["anchor"],"production_rpo_rto":False}
            else:
                require(a.tenant is not None and a.dest is not None,"REPORT_ARGS")
                raw,anchor=report(svc,a.tenant,store,key)
                if a.operation=="compare":
                    require(a.previous and a.anchor,"PREVIOUS_ARGS")
                    old=parse(private_read(a.previous,MAX_REPORT),a.anchor,keys["audit"])
                    result=compare(old,parse(raw,anchor,keys["audit"]))
                else:result={}
                write_private(a.dest,raw)
                result.update(anchor=anchor,tenant=a.tenant)
        print(json.dumps(result,sort_keys=True));return 0
    except Exception:
        print("HOLD_RESILIENCE: revisar permisos, generación, ancla, integridad y alcance; no borrar ni promover.")
        return 1
if __name__=="__main__":raise SystemExit(main())
