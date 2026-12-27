"""Comandos explícitos del laboratorio. No gestiona sistemas reales."""
import argparse
import json
import os
from pathlib import Path
from .crypto import new_keyring,load_keyring,canonical,write_private
from .db import Database,init_sqlite
from .service import seed
from .backup import backup,ledger_export,restore_candidate,audit_check

def credentials_path(root):
    root=Path(root)
    return root.parent/(root.name+"-credentials.json")

def setup(root,dsn_file=None):
    if credentials_path(root).exists(): raise FileExistsError("credenciales de fixture ya existen")
    if dsn_file:
        root.mkdir(mode=0o700,parents=False,exist_ok=False)
        db=Database(dsn=Path(dsn_file).read_text().strip())
    else:
        root.mkdir(mode=0o700,parents=False,exist_ok=False)
        init_sqlite(root/"lab.db")
        db=Database(sqlite_path=root/"lab.db")
    write_private(root/"keys.json",canonical(new_keyring()))
    records=seed(db)
    write_private(credentials_path(root),canonical(records))
    return {"root":str(root),"users":len(records),"credentials":str(credentials_path(root))+" (no publicar/mostrar)"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dir",default=".lab32")
    sub=p.add_subparsers(dest="command",required=True)
    setup_p=sub.add_parser("init"); setup_p.add_argument("--dsn-file")
    sub.add_parser("audit")
    sub.add_parser("soc-sweep",help="evaluar sólo activos sintéticos de la instancia SQLite local; una ejecución")
    sub.add_parser("siem-tick",help="procesar una tanda acotada por tenant de la instancia SQLite de aula")
    x=sub.add_parser("siem-export",help="exportar eventos normalizados retenidos de un tenant a un archivo privado");x.add_argument("tenant");x.add_argument("name")
    v=sub.add_parser("siem-verify",help="verificar HMAC local de un archivo exportado");v.add_argument("name")
    sub.add_parser("migrate",help="migrar SQLite de aula v1/v2/v3/v4/v5/v6/v7 a v8 con servidor detenido")
    b=sub.add_parser("backup"); b.add_argument("name")
    l=sub.add_parser("ledger"); l.add_argument("name")
    r=sub.add_parser("restore"); r.add_argument("archive");r.add_argument("ledger");r.add_argument("candidate")
    a=p.parse_args();root=Path(a.dir)
    # CLI only accepts filenames inside the lab; do not publish outputs.
    def inside(name):
        if Path(name).name!=name or name in ("","..",".","lab.db","keys.json","credentials.json"):
            raise ValueError("nombre reservado / fuera de laboratorio")
        return root/name
    if a.command=="init": out=setup(root,a.dsn_file)
    elif a.command=="migrate":
        from .migrations import migrate_sqlite
        out=migrate_sqlite(root/"lab.db")
    else:
        db=Database(sqlite_path=root/"lab.db"); keys=load_keyring(root/"keys.json")
        if a.command=="audit":out=audit_check(db,keys)
        elif a.command=="soc-sweep":
            from .service import Service
            from .soc import sweep_tenant
            from .migrations import assert_schema
            svc=Service(db,keys);out={"assets":0,"opened":0,"changed":0,"untracked":0}
            with db.tx(True) as c:
                assert_schema(c);svc.ready(c)
                for t in c.all("SELECT id FROM tenants ORDER BY id"):
                    c.tenant(t["id"],True)
                    for k,v in sweep_tenant(svc,c,t["id"]).items():out[k]+=v
        elif a.command=="siem-tick":
            from .service import Service
            from .siem import tick_tenant
            from .migrations import assert_schema
            svc=Service(db,keys);out={"batches":0,"events":0,"held":0,"pruned":0,"opened":0,"changed":0,"untracked":0}
            with db.tx(True) as c:
                assert_schema(c);svc.ready(c)
                for t in c.all("SELECT id FROM tenants ORDER BY id"):
                    c.tenant(t["id"],True)
                    for k,v in tick_tenant(svc,c,t["id"]).items():out[k]+=v
        elif a.command=="siem-export":
            from .service import Service
            from .siem import export_tenant
            from .migrations import assert_schema
            svc=Service(db,keys)
            with db.tx() as c:
                assert_schema(c);c.tenant(a.tenant)
                record=export_tenant(svc,c,a.tenant)
            write_private(inside(a.name),canonical(record));out={"exported":len(record["archive"]["events"])}
        elif a.command=="siem-verify":
            from .service import Service
            from .siem import verify_archive
            from .agent_client import private_read
            try:record=json.loads(private_read(inside(a.name),2_000_000))
            except (OSError,ValueError):raise ValueError("archivo inválido") from None
            out={"verified":verify_archive(Service(db,keys),record)}
            if not out["verified"]:raise ValueError("HMAC de archivo no coincide")
        elif a.command=="backup":out=backup(db,keys,inside(a.name))
        elif a.command=="ledger":write_private(inside(a.name),ledger_export(db,keys));out={"ledger":"creado"}
        else:out=restore_candidate(inside(a.archive),inside(a.candidate),inside(a.ledger).read_bytes(),keys)
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
