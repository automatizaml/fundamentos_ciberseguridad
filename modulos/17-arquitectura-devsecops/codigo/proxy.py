"""Contexto de borde simbólico. No es proxy ni acepta tráfico."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Salto:
    peer:str
    scheme:str
    host:str
    prefijo:str
EDGE=Salto("edge-lab","https","app.lab.test","/portal")
def contexto(salto):
    # El peer representa identidad verificada por otro componente, no una cabecera.
    if salto.peer!="edge-lab":return None
    if (salto.scheme,salto.host,salto.prefijo)!=("https","app.lab.test","/portal"):return None
    return {"scheme":salto.scheme,"host":salto.host,"root_path":salto.prefijo}
def url_publica(salto,ruta):
    c=contexto(salto)
    if c is None or ruta not in {"/inicio","/salud"}:return None
    return c["scheme"]+"://"+c["host"]+c["root_path"]+ruta
def ejemplo():
    return {"edge":url_publica(EDGE,"/inicio"),
            "directo":url_publica(Salto("directo","https","app.lab.test","/portal"),"/inicio")}
if __name__=="__main__":print(ejemplo())
