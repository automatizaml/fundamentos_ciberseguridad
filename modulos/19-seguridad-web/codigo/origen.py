"""Origen exacto de un fixture; no acceso a red ni resolución DNS."""
from urllib.parse import urlsplit
ORIGENES={"https://portal.lab.test":("https","portal.lab.test",443),
          "https://api.lab.test":("https","api.lab.test",443),
          "https://portal.lab.test:8443":("https","portal.lab.test",8443)}
def origen(valor):
    if not isinstance(valor,str) or valor not in ORIGENES:return None
    p=urlsplit(valor)
    return p.scheme,p.hostname,p.port or 443
def mismo(a,b):
    x=origen(a);return x is not None and x==origen(b)
def ejemplo():return {"igual":mismo("https://portal.lab.test","https://portal.lab.test"),"otro_host":mismo("https://portal.lab.test","https://api.lab.test"),"otro_puerto":mismo("https://portal.lab.test","https://portal.lab.test:8443")}
if __name__=="__main__":print(ejemplo())
