"""Política de lectura de registros ficticios en memoria; no servidor ni consultas."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Contexto:
    usuario:str
    tenant:str
    roles:frozenset
@dataclass(frozen=True)
class Registro:
    id:str
    tenant:str
    propietario:str

def permite(c,r):
    return bool(c.usuario and c.tenant and c.tenant==r.tenant and
                ("lector_equipo" in c.roles or ("lector_propio" in c.roles and c.usuario==r.propietario)))

def demo():
    c=Contexto("U1","T1",frozenset({"lector_propio"}))
    return [permite(c,r) for r in [Registro("D1","T1","U1"),Registro("D2","T1","U2"),Registro("D3","T2","U1")]]
if __name__=="__main__": print(demo())
