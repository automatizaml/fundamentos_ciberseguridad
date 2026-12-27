"""Recorrido ejecutable sin servidor, sin tokens o credenciales en salida."""
import asyncio,json,tempfile
from pathlib import Path
import httpx
from .api import create_app
from .backup import backup,ledger_export,restore_candidate,audit_check
from .cli import setup,credentials_path
from .crypto import load_keyring
from .db import Database
from .service import Service

async def main():
    with tempfile.TemporaryDirectory() as work:
        root=Path(work)/"lab";setup(root)
        records={r["login"]:r["password"] for r in json.loads(credentials_path(root).read_text())}
        keys=load_keyring(root/"keys.json");db=Database(sqlite_path=root/"lab.db");s=Service(db,keys)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=create_app(s)),base_url="http://lab.test") as c:
            async def token(login):
                r=await c.post("/login",json={"login":login,"password":records[login]});r.raise_for_status()
                return {"Authorization":"Bearer "+r.json()["access_token"]}
            editor=await token("lab-a-editor"); other=await token("lab-b-manager"); manager=await token("lab-a-manager")
            r=await c.post("/docs",headers=editor,json={"purpose":"operations","text":"documento ficticio de ejemplo"})
            r.raise_for_status();doc=r.json();url="/docs/"+doc["id"]
            positive=(await c.get(url,headers=editor)).status_code
            negative=(await c.get(url,headers=other)).status_code
            intent=(await c.post(url+"/intent",headers=editor,json={"version":1,"digest":doc["digest"],"confirm":True,"idempotency_key":"demo-0001"})).status_code
            archive=root/"copy.enc";backup(db,keys,archive)
            suppressed=(await c.delete(url,headers=manager)).status_code
            gone=(await c.get(url,headers=manager)).status_code
            restore=restore_candidate(archive,root/"candidate.db",ledger_export(db,keys),keys)
            metrics=(await c.get("/metrics")).status_code
            result={"create":r.status_code,"read":positive,"cross_tenant":negative,"intent":intent,
                    "suppress":suppressed,"read_suppressed":gone,"restore":restore["state"],"metrics":metrics,
                    "audit_verified":bool(audit_check(db,keys))}
            assert result=={"create":201,"read":200,"cross_tenant":404,"intent":200,"suppress":204,"read_suppressed":404,
                            "restore":"RESTORE_PENDING","metrics":200,"audit_verified":True}
            print(json.dumps(result,indent=2))
if __name__=="__main__":asyncio.run(main())
