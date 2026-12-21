"""Un contexto interno de identidad y tarea; no implementa autenticación."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Identidad:
    id:str
    tenant:str
    activo:bool
    acciones:frozenset
IDENTIDADES={"AUTOR-A":Identidad("AUTOR-A","A",True,frozenset({"resumir"})),
             "AUTOR-B":Identidad("AUTOR-B","B",True,frozenset({"resumir"})),
             "BAJA-A":Identidad("BAJA-A","A",False,frozenset({"resumir"}))}
@dataclass(frozen=True)
class Tarea:
    id:str
    actor:str
    tenant:str
    recurso:str
    accion:str
RECURSOS={("A","D-1"),("B","D-1"),("B","D-2")}
def crear(actor,tenant_declarado,recurso,accion):
    s=IDENTIDADES.get(actor)
    if s is None or not s.activo or s.tenant!=tenant_declarado or accion not in s.acciones:return None
    if (s.tenant,recurso) not in RECURSOS:return None
    return Tarea("T-1",s.id,s.tenant,recurso,accion)
def verificar(tarea,identidades=IDENTIDADES):
    if not isinstance(tarea,Tarea):return False
    s=identidades.get(tarea.actor)
    return bool(s and s.activo and s.tenant==tarea.tenant and tarea.accion in s.acciones and (tarea.tenant,tarea.recurso) in RECURSOS)
def ejemplo():
    x=crear("AUTOR-A","A","D-1","resumir")
    return {"valido":verificar(x),"otro":crear("AUTOR-A","B","D-1","resumir") is None,
            "ausente":crear("AUTOR-A","A","D-2","resumir") is None}
if __name__=="__main__":print(ejemplo())
