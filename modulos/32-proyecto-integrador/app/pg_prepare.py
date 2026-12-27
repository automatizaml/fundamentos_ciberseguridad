"""Generador de archivos privados sólo del candidato PostgreSQL de aula."""
import argparse
import getpass
import secrets
from urllib.parse import quote
from pathlib import Path
from .crypto import write_private
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("step",choices=["admin","dsn","worker"])
    p.add_argument("--keys",type=Path,default=Path(".lab32/keys.json"))
    args=p.parse_args()
    if args.step=="admin":
        write_private(Path(".lab32-pg-admin"),secrets.token_urlsafe(32).encode())
        print("Creado archivo privado de bootstrap, no mostrar.")
    elif args.step=="worker":
        from .pg_siem_worker import prepare_audit
        pw=getpass.getpass("Password sintético asignado a lab32_worker_runtime: ")
        if not 20<=len(pw)<=256:raise ValueError("usar secreto largo aleatorio de laboratorio")
        prepare_audit(args.keys,Path(".lab32-pg-worker-audit.json"))
        write_private(Path(".lab32-pg-worker-dsn"),f"postgresql://lab32_worker_runtime:{quote(pw,safe='')}@127.0.0.1:55432/lab32".encode())
        print("Archivos privados para worker creados; sin clave documental o backup.")
    else:
        def prompt(role):
            pw=getpass.getpass(f"Password sintético asignado a {role}: ")
            if len(pw)<20:raise ValueError("usar secreto largo aleatorio de laboratorio")
            return quote(pw,safe="")
        a=prompt("lab32_bootstrap");b=prompt("lab32_runtime")
        for file,role,password,host,port in [
            (".lab32-pg-seed-dsn","lab32_bootstrap",a,"127.0.0.1",55432),
            (".lab32-pg-dsn","lab32_runtime",b,"db",5432),
            (".lab32-pg-host-dsn","lab32_runtime",b,"127.0.0.1",55432)]:
            write_private(Path(file),f"postgresql://{role}:{password}@{host}:{port}/lab32".encode())
        print("Archivos privados DSN creados. Sólo red aislada de aula; no publicar.")
if __name__=="__main__":main()
