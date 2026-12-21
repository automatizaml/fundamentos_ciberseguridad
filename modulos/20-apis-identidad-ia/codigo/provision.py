"""JML: modelo de asignaciones y versión de permisos, sin SCIM remoto."""
from dataclasses import dataclass,replace
@dataclass(frozen=True)
class Cuenta:
    uid:str;tenant:str;roles:frozenset;activa:bool;version:int
def mover(c, roles):
    return replace(c,roles=frozenset(roles),version=c.version+1)
def baja(c):return replace(c,activa=False,roles=frozenset(),version=c.version+1)
def token_vigente(c,v):return c.activa and c.version==v
def demo():
    c=Cuenta("u1","A",frozenset({"editor"}),True,1);d=mover(c,{"lector"});b=baja(d)
    return {"inicial":token_vigente(c,1),"token_obsoleto":token_vigente(d,1),
            "nuevo":token_vigente(d,2),"baja":token_vigente(b,3)}
if __name__=="__main__":print(demo())
