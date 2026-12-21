"""RBAC + ABAC + relación de objeto. Sin dato de autoridad del cuerpo."""
from dataclasses import dataclass
from identidad import A,B,BOT,Principal
@dataclass(frozen=True)
class Doc:
    id:int
    tenant:str
    dueño:str
    lectores:frozenset[str]
    estado:str
DOCS={1:Doc(1,"A","u1",frozenset({"u3"}),"borrador"),2:Doc(2,"B","u2",frozenset(),"borrador"),
      3:Doc(3,"A","u1",frozenset({"u3"}),"firmado")}
def decidir(s,p,accion,doc):
    if not s.activo or s.tenant!=doc.tenant or accion not in p:return False
    if accion=="doc:read":return "lector" in s.roles and (s.sid==doc.dueño or s.sid in doc.lectores)
    if accion=="doc:edit":return "editor" in s.roles and s.sid==doc.dueño and doc.estado=="borrador"
    return False
def demo():
    s={"doc:read","doc:edit"}
    return {"leer_A":decidir(A,s,"doc:read",DOCS[1]),"otro":decidir(A,s,"doc:read",DOCS[2]),
            "firmado":decidir(A,s,"doc:edit",DOCS[3]),"scope":decidir(A,{"doc:read"},"doc:edit",DOCS[1]),
            "bot":decidir(BOT,s,"doc:read",DOCS[1])}
if __name__=="__main__":print(demo())
