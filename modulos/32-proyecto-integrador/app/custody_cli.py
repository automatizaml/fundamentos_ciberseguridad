"""Operador offline de custodia y copia coordinada SQLite, sólo VM propia de aula."""
import argparse
import json
import os
from pathlib import Path
from .agent_client import private_read
from .archive_tiers import require,hexstr
from .crypto import validate_keyring
from .db import Database
from .history_schema import present,install_sqlite
from .history_store import load_storage
from .custody_binding import bind_sqlite
from .custody_backup import create_bundle,restore_bundle
from .log_reader import private_dir
from .backup import ledger_export

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("operation",choices=("bind","backup","restore","ledger"))
    p.add_argument("--dir",required=True,type=Path);p.add_argument("--dest",type=Path)
    p.add_argument("--bundle",type=Path);p.add_argument("--anchor");p.add_argument("--ledger",type=Path)
    p.add_argument("--authorized-disposable-linux-vm",action="store_true")
    a=p.parse_args()
    if os.getuid()==0 or not a.authorized_disposable_linux_vm:p.error("VM propia aislada, no root")
    try:
        root=a.dir
        with private_dir(root):
            keys=validate_keyring(json.loads(private_read(root/"keys.json",32768)))
            key=private_read(root/"history.key",64).decode("ascii");require(hexstr(key,64),"HISTORY_KEY")
            if a.operation=="restore":
                require(a.dest and a.bundle and a.anchor and a.ledger,"RESTORE_ARGS")
                result=restore_bundle(a.bundle,a.dest,a.anchor,private_read(a.ledger,1024*1024),keys,key)
            else:
                # DB is private owned file (private_read checks shape but would load entire DB).
                import stat
                path=root/"lab.db";st=path.lstat()
                require(stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and not st.st_mode&0o077 and st.st_nlink==1,"PRIVATE_DB")
                db=Database(sqlite_path=path)
                if a.operation=="bind":
                    r=json.loads(private_read(root/"history.s3.read.json",16384));w=json.loads(private_read(root/"history.s3.write.json",16384))
                    require(not ({x["access"] for x in r["stores"]}&{x["access"] for x in w["stores"]})
                            and not ({x["secret"] for x in r["stores"]}&{x["secret"] for x in w["stores"]}),"ROLE_CREDENTIAL_REUSE")
                    read,_=load_storage(root);write,_=load_storage(root,write=True)
                    require(read.binding==write.binding and read.binding.startswith("dual-s3:"),"CUSTODY_CONFIG")
                    with db.tx() as c:installed=present(c)
                    if not installed:install_sqlite(db)
                    bind_sqlite(db,read.binding);result={"bound":True,"mode":"dual-s3"}
                elif a.operation=="backup":
                    require(a.dest is not None,"BACKUP_ARGS")
                    store,_=load_storage(root)
                    result=create_bundle(db,keys,key,store,a.dest)
                else:
                    require(a.dest is not None,"LEDGER_ARGS")
                    from .crypto import write_private
                    write_private(a.dest,ledger_export(db,keys));result={"ledger_written":True}
        print(json.dumps(result,sort_keys=True));return 0
    except Exception:
        print("HOLD_CUSTODY: validar permisos, ancla, configuración, cuota e integridad; no promover ni borrar evidencia")
        return 1
if __name__=="__main__":raise SystemExit(main())
