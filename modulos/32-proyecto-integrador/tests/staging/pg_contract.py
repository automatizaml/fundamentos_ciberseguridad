"""Aceptación PostgreSQL REAL, opt-in. Sólo fixture nuevo LAB32 loopback 55432.
No se descubre ningún destino, ni se opera con clusters corporativos.
Ejecutar desde la raíz del módulo con: python -m tests.staging.pg_contract --fresh-lab
"""
import argparse
import asyncio
import base64
from app.mfa import totp
import json
from pathlib import Path
import httpx
from app.api import create_app
from app.cli import credentials_path
from app.crypto import load_keyring
from app.db import Database
from app.migrations import assert_schema
from app.service import Service

async def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--fresh-lab",action="store_true",required=True)
    p.parse_args()
    # La dependencia se instala únicamente dentro de la VM autorizada.
    from psycopg.conninfo import conninfo_to_dict
    dsn=Path(".lab32-pg-host-dsn").read_text().strip()
    info=conninfo_to_dict(dsn)
    if set(info)!={"user","password","host","port","dbname"} or any(info.get(k)!=v for k,v in {
        "host":"127.0.0.1","port":"55432","dbname":"lab32","user":"lab32_runtime"}.items()):
        raise RuntimeError("DSN no corresponde al fixture loopback")
    db=Database(dsn=dsn)
    with db.tx() as c:
        assert_schema(c)
        row=c.one("""SELECT current_user AS usr,current_database() AS db,
                   pg_has_role(current_user,'lab32_app','MEMBER') AS app,
                   pg_has_role(current_user,'lab32_owner','MEMBER') AS owner,
                   rolsuper,rolbypassrls FROM pg_roles WHERE rolname=current_user""")
        if row["usr"]!="lab32_runtime" or row["db"]!="lab32" or not row["app"] or row["owner"] or row["rolsuper"] or row["rolbypassrls"]:
            raise RuntimeError("rol runtime incorrecto")
        if [r["id"] for r in c.all("SELECT id FROM tenants ORDER BY id")]!=["lab-a","lab-b"]:
            raise RuntimeError("no es fixture de dos tenants")
        if c.one("SELECT count(*) AS n FROM users")["n"]!=6:
            raise RuntimeError("usar base nueva con seis usuarios")
        for tenant in ("lab-a","lab-b"):
            c.tenant(tenant)
            if c.one("SELECT count(*) AS n FROM docs")["n"]!=0: raise RuntimeError("fixture no vacío")
    root=Path(".lab32")
    records={r["login"]:r for r in json.loads(credentials_path(root).read_text())}
    s=Service(db,load_keyring(root/"keys.json")); url="https://127.0.0.1:9443"
    transport=httpx.ASGITransport(app=create_app(s))
    clients=[httpx.AsyncClient(transport=transport,base_url=url,headers={"Origin":url,"X-Lab32-Request":"1"}) for _ in range(3)]
    checks=0
    def check(condition,name):
        nonlocal checks
        if not condition: raise RuntimeError("contrato no cumplido: "+name)
        checks+=1
    async def login(c,name,pw=None):
        r=await c.post("/ui/api/login",json={"login":name,"password":pw or records[name]["password"]})
        check(r.status_code==200,"login")
    async def login_with_recovery(c,creds,code):
        check((await c.post("/ui/api/login",json={**creds,"factor":code})).status_code==200,"recuperación MFA")
    try:
        m,b,e=clients
        await login(m,"lab-a-manager"); await login(b,"lab-b-manager");await login(e,"lab-a-editor")
        user=(await m.post("/ui/api/users",json={"alias":"aceptacion","role":"editor"}))
        check(user.status_code==201,"alta de identidad")
        check(len((await m.get("/ui/api/users")).json()["users"])==4,"listado de tenant")
        check(len((await b.get("/ui/api/users")).json()["users"])==3,"aislamiento de usuarios")
        target="/ui/api/users/"+records["lab-a-editor"]["uid"]
        check((await b.put(target,json={"expected_revision":1,"role":"reader","enabled":True})).status_code==404,"mutación cruzada")
        d=await e.post("/ui/api/docs",json={"purpose":"operations","text":"documento fase PostgreSQL sintético"})
        check(d.status_code==201,"creación documental")
        path="/ui/api/docs/"+d.json()["id"]
        check((await b.get(path)).status_code==404,"aislamiento documental")
        check((await e.get(path)).status_code==200,"lectura propia")
        updates=await asyncio.gather(m.put(target,json={"expected_revision":1,"role":"reader","enabled":True}),
                                     m.put(target,json={"expected_revision":1,"role":"editor","enabled":False}))
        check(sorted(r.status_code for r in updates)==[200,409],"CAS concurrente")
        check((await e.get("/ui/api/me")).status_code==401,"revocación efectiva")
        check((await m.get("/ui/api/audit/check")).json()["status"]=="valid","auditoría propia")
        with db.tx() as c:
            c.tenant("lab-b")
            check(c.one("SELECT count(*) AS n FROM docs")["n"]==0,"RLS SQL directa")
        # Otra transacción/conexión SIN contexto no hereda el tenant.
        with db.tx() as c: check(c.one("SELECT count(*) AS n FROM docs")["n"]==0,"contexto no heredado")
        # MFA real con biblioteca + persistencia/RLS PostgreSQL; sólo la cuenta ficticia.
        initial=await m.post("/ui/api/mfa/start",json={"password":records["lab-a-manager"]["password"]})
        check(initial.status_code==200,"alta MFA")
        setup=initial.json()
        done=await m.post("/ui/api/mfa/confirm",json={"enrollment":setup["enrollment"],
            "code":totp(base64.b32decode(setup["secret_base32"]),s.now())})
        check(done.status_code==200,"confirmar MFA")
        codes=done.json()["recovery_codes"]
        check((await m.get("/ui/api/me")).status_code==401,"revocación tras activar MFA")
        creds={"login":"lab-a-manager","password":records["lab-a-manager"]["password"]}
        check((await m.post("/ui/api/login",json=creds)).status_code==401,"segundo factor requerido")
        await login_with_recovery(m,creds,codes[0])
        check((await m.get("/ui/api/mfa")).json()["recovery_remaining"]==7,"consumo recuperación")
        check((await e.post("/ui/api/login",json={**creds,"factor":codes[0]})).status_code==401,"no replay recuperación")
        with db.tx() as c:
            c.tenant("lab-b")
            check(c.one("SELECT count(*) AS n FROM mfa_active")["n"]==0,"RLS MFA")
        print(json.dumps({"status":"PASS_PG_FIXTURE","checks":checks,"scope":"synthetic-local"}))
    finally:
        for c in clients:
            try: await c.post("/ui/api/logout",json={})
            finally: await c.aclose()
if __name__=="__main__":
    try: asyncio.run(main())
    except Exception as e:
        # No imprimir DSN, respuestas, parámetros, claves o trazas con secretos.
        print("HOLD_PG:",type(e).__name__); raise SystemExit(1)
