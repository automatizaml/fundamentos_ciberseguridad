"""Identidades sintéticas ya autenticadas por el fixture, no sistema de login."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Actor:
    nombre:str
    tenant:str
    rol:str
    activo:bool=True
ACTORES={"ana":Actor("ana","A","autor"),"bea":Actor("bea","B","autor"),"leo":Actor("leo","A","lector"),"rev":Actor("rev","A","autor",False)}
def resolver(nombre,tenant):
    a=ACTORES.get(nombre) if isinstance(nombre,str) else None
    if a is None or a.activo is not True or a.tenant!=tenant:raise PermissionError("ámbito")
    return a
def autorizado(a,operacion,tenant):
    return isinstance(a,Actor) and ACTORES.get(a.nombre)==a and a.activo is True and tenant==a.tenant and operacion in {"autor":{"leer","firmar"},"lector":{"leer"}}.get(a.rol,set())
def ejemplo():
    a=resolver("ana","A")
    return {"leer_A":autorizado(a,"leer","A"),"leer_B":autorizado(a,"leer","B"),"lector_firma":autorizado(resolver("leo","A"),"firmar","A")}
if __name__=="__main__":print(ejemplo())
