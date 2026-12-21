"""Álgebra de políticas de fila (modelo offline), sin motor PostgreSQL."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Fila:
    tenant:str
    estado:str
def politica(tenant,fila,roles,restriccion=True):
    # OR de las permisivas aplicables, AND de restrictivas aplicables.
    if tenant not in ("A","B") or not isinstance(fila,Fila):return False
    if not isinstance(roles,tuple) or any(type(p) is not bool for p in roles) or type(restriccion) is not bool:return False
    return any(roles) and restriccion and fila.tenant==tenant
def cambio(tenant,anterior,nueva):
    return politica(tenant,anterior,(True,)) and politica(tenant,nueva,(True,))
def ejemplo():return {"a":politica("A",Fila("A","borrador"),(True,)),"b":politica("A",Fila("B","borrador"),(True,)),
                      "sin_permisiva":politica("A",Fila("A","borrador"),()),"mover":cambio("A",Fila("A","borrador"),Fila("B","borrador"))}
if __name__=="__main__":print(ejemplo())
