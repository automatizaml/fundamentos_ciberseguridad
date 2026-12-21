"""Modelo acotado de origen web y decisión CORS; no realiza peticiones."""
import re
from urllib.parse import urlsplit
HOST=re.compile(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+test",re.ASCII)
def origen(s):
    if type(s) is not str or len(s)>253 or any(ord(x)<33 or ord(x)>126 for x in s):raise ValueError("origen")
    try:
        u=urlsplit(s)
        p=u.port
    except ValueError as e:raise ValueError("puerto o URL") from e
    if (u.scheme not in {"https","http"} or not u.hostname or not HOST.fullmatch(u.hostname)
        or u.username is not None or u.password is not None or u.path or u.query or u.fragment
        or "?" in s or "#" in s or u.netloc.endswith(":") or p==0):
        raise ValueError("origen de aula")
    return u.scheme,u.hostname,p if p is not None else (443 if u.scheme=="https" else 80)
PERMITIDOS={origen("https://app.lab.test")}
def cors(valor,metodo,cabeceras=(),credenciales=False):
    try:o=origen(valor)
    except ValueError:return None
    if o not in PERMITIDOS or metodo not in {"GET","POST"} or type(credenciales) is not bool:return None
    if any(type(x) is not str or x.lower() not in {"content-type","x-lab-request"} for x in cabeceras):return None
    # La comparación usa la tupla; la respuesta usa la serialización canónica.
    out={"Access-Control-Allow-Origin":"https://app.lab.test","Vary":"Origin"}
    if credenciales:out["Access-Control-Allow-Credentials"]="true"
    return out
def ejemplo():return {"igual":origen("https://app.lab.test")==origen("https://app.lab.test:443"),
                       "permitido":cors("https://app.lab.test","GET"),
                       "otro":cors("https://otro.lab.test","GET")}
if __name__=="__main__":print(ejemplo())
