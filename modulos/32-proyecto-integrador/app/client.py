"""Cliente de recorrido para el sandbox HTTPS fijo en loopback (no escanea ni envía fuera)."""
import argparse,json,ssl
from pathlib import Path
import httpx
from .cli import credentials_path

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dir",default=".lab32")
    p.add_argument("--tls",default=".lab32-tls")
    p.add_argument("--edge",action="store_true",help="8443 por Nginx; de otro modo 9443 Uvicorn directo")
    a=p.parse_args()
    records={r["login"]:r["password"] for r in json.loads(credentials_path(Path(a.dir)).read_text())}
    ctx=ssl.create_default_context(cafile=str(Path(a.tls)/"ca.pem"))
    port=8443 if a.edge else 9443
    with httpx.Client(base_url=f"https://127.0.0.1:{port}",verify=ctx,trust_env=False,timeout=10) as c:
        def login(name):
            r=c.post("/login",json={"login":name,"password":records[name]});r.raise_for_status()
            return {"Authorization":"Bearer "+r.json()["access_token"]}
        first=login("lab-a-editor");other=login("lab-b-manager")
        r=c.post("/docs",headers=first,json={"purpose":"operations","text":"documento ficticio loopback"})
        r.raise_for_status();url="/docs/"+r.json()["id"]
        observed={"create":r.status_code,
                  "own":c.get(url,headers=first).status_code,
                  "cross":c.get(url,headers=other).status_code,
                  "metrics":c.get("/metrics").status_code,
                  "logout":c.post("/logout",headers=first,json={}).status_code,
                  "revoked":c.get("/me",headers=first).status_code}
        c.post("/logout",headers=other,json={}).raise_for_status()
        expected={"create":201,"own":200,"cross":404,"metrics":404 if a.edge else 200,"logout":204,"revoked":401}
        print(json.dumps(observed,indent=2))
        if observed!=expected:raise SystemExit("contrato no cumplido")
if __name__=="__main__":main()
