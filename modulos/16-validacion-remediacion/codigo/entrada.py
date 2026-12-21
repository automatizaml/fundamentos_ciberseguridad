"""Contrato estricto de documento; acepta solo JSON de aula, sin ficheros."""
import json,re,unicodedata
ID=re.compile(r"[A-Z][A-Z0-9-]{0,15}",re.ASCII)
def identificador(x):
    if type(x) is not str or not ID.fullmatch(x):raise ValueError("identificador")
    return x
def texto(x,limite=80):
    if type(x) is not str:raise ValueError("tipo")
    n=unicodedata.normalize("NFC",x)
    if any(unicodedata.category(c).startswith("C") for c in n):raise ValueError("control")
    if not 1<=len(n)<=limite or len(n.encode("utf-8"))>4*limite:
        raise ValueError("longitud")
    if n.strip()!=n:raise ValueError("espacios externos")
    return n
def pares(p):
    d={}
    for k,v in p:
        if k in d:raise ValueError("duplicado")
        d[k]=v
    return d
def constante(x):raise ValueError("constante numérica")
def carga(raw):
    if type(raw) is not bytes or len(raw)>1024:raise ValueError("tamaño")
    try:
        x=json.loads(raw.decode("utf-8"),object_pairs_hook=pares,parse_constant=constante)
    except (UnicodeError,RecursionError) as e:raise ValueError("codificación o profundidad") from e
    if type(x) is not dict or set(x)!={"id","titulo","version"}:raise ValueError("esquema")
    if type(x["version"]) is not int or not 1<=x["version"]<=10**6:raise ValueError("versión")
    return {"id":identificador(x["id"]),"titulo":texto(x["titulo"]),"version":x["version"]}
def ejemplo():return carga('{"id":"D-1","titulo":"Informe de gestión","version":1}'.encode())
if __name__=="__main__":print(ejemplo())
