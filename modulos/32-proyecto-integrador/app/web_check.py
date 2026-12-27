"""Aceptación web sobre HTTPS verificado. Sólo instancia nueva LAB32 propia y loopback."""
import argparse
import json
import ssl
from pathlib import Path
import httpx
from .cli import credentials_path

def contract(url,ctx,records,edge=False):
    """Verifica HTTP real; NO ejecuta JavaScript, renderiza ni certifica seguridad visual."""
    h={"Origin":url,"X-Lab32-Request":"1"}
    checks=[]
    def check(ok,label):
        if not ok: raise RuntimeError("contrato no cumplido: "+label)
        checks.append(label)
    def client(): return httpx.Client(base_url=url,verify=ctx,trust_env=False,timeout=10,headers=h)
    def login(c,name,password=None):
        r=c.post("/ui/api/login",json={"login":name,"password":password or records[name]})
        check(r.status_code==200,"login "+name.split("-")[-1])
        check(all(x in r.headers.get("set-cookie","").lower() for x in ("httponly","secure","samesite=strict","__host-lab32")),"cookie flags")
        check("access_token" not in r.json(),"sin token JSON")
    with client() as m,client() as b,client() as e:
        try:
            check(m.get("/ready").status_code==200,"ready")
            root=m.get("/")
            check(root.status_code==200 and "script-src 'self'" in root.headers.get("content-security-policy",""),"HTML y CSP")
            for name in ("app.js","style.css"): check(m.get("/ui/assets/"+name).status_code==200,"asset "+name)
            check(m.get("/metrics").status_code==(404 if edge else 200),"métricas alcance")
            login(m,"lab-a-manager");login(b,"lab-b-manager")
            ua=m.get("/ui/api/users").json()["users"];ub=b.get("/ui/api/users").json()["users"]
            check(len(ua)==len(ub)==3,"fixture nuevo")
            # Falla antes de escribir si el fixture ya contiene documentos o usuarios externos.
            for c in (m,b):
                check(c.get("/ui/api/overview").json()["documents"]=={},"fixture sin documentos")
            r=m.post("/ui/api/users",json={"alias":"webcheck","role":"editor"})
            check(r.status_code==201,"alta")
            user=r.json(); path="/ui/api/users/"+user["id"]
            login(e,user["login"],user["initial_password"])
            check(b.put(path,json={"expected_revision":1,"role":"reader","enabled":False}).status_code==404,"ACL identidad cruzada")
            d=e.post("/ui/api/docs",json={"purpose":"operations","text":"Documento sintético aceptación TLS"})
            check(d.status_code==201,"crear documento")
            doc="/ui/api/docs/"+d.json()["id"]
            check(b.get(doc).status_code==404,"ACL documental cruzada")
            check(e.get(doc).status_code==200,"leer documento")
            check(m.put(path,json={"expected_revision":1,"role":"reader","enabled":True}).status_code==200,"cambiar rol")
            check(e.get("/ui/api/me").status_code==401,"revocación sesión")
            check(m.put(path,json={"expected_revision":1,"role":"editor","enabled":True}).status_code==409,"revisión obsoleta")
            check(m.get("/ui/api/audit/check").json()["status"]=="valid","cadena HMAC")
            check(m.post("/ui/api/logout",json={}).status_code==204,"logout")
            check(m.get("/ui/api/me").status_code==401,"logout revocado")
        finally:
            for c in (m,b,e):
                try: c.post("/ui/api/logout",json={})
                except httpx.HTTPError: pass
    return {"status":"PASS_HTTP_FIXTURE","checks":len(checks),"evidence":checks,"scope":"HTTPS local; no browser"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fresh-lab",action="store_true",required=True,help="confirmar fixture nuevo, nunca producción")
    p.add_argument("--dir",default=".lab32");p.add_argument("--tls",default=".lab32-tls")
    p.add_argument("--edge",action="store_true")
    a=p.parse_args()
    records={x["login"]:x["password"] for x in json.loads(credentials_path(Path(a.dir)).read_text())}
    ctx=ssl.create_default_context(cafile=str(Path(a.tls)/"ca.pem"))
    port=8443 if a.edge else 9443
    print(json.dumps(contract(f"https://127.0.0.1:{port}",ctx,records,a.edge),ensure_ascii=False,indent=2))
if __name__=="__main__":
    try: main()
    except Exception as e:
        # No imprimir credenciales ni cuerpos de respuesta.
        print("HOLD_WEB:",type(e).__name__)
        raise SystemExit(1)
