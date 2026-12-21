"""Autorización por objeto y operación con identidades de fixture, ninguna autenticación."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Actor:
    id:str
    tenant:str
    rol:str
    activo:bool
@dataclass(frozen=True)
class Documento:
    tenant:str
    id:int
    titulo:str
    estado:str
    acl:tuple
ACTORES={"ana":Actor("ana","A","autor",True),"leo":Actor("leo","A","lector",True),
         "bea":Actor("bea","B","autor",True),"rev":Actor("rev","A","autor",False)}
DOCS={("A",1):Documento("A",1,"Contrato A","borrador",("ana","leo","rev")),
      ("A",2):Documento("A",2,"Reservado A","firmado",("ana",)),
      ("B",1):Documento("B",1,"Contrato B","borrador",("bea",)),
      ("B",3):Documento("B",3,"Exclusivo B","borrador",("bea",))}
def obtener(sujeto,tenant,id,accion):
    if not isinstance(sujeto,str) or not isinstance(tenant,str) or type(id) is not int:return None
    a=ACTORES.get(sujeto);d=DOCS.get((tenant,id))
    if a is None or d is None or not a.activo or a.tenant!=d.tenant or a.id not in d.acl:return None
    if accion=="leer":return d
    if accion=="editar" and a.rol=="autor" and d.estado=="borrador":return d
    return None
def dto(d):return None if d is None else {"id":d.id,"titulo":d.titulo,"estado":d.estado}
def ejemplo():
    return {"propio":dto(obtener("ana","A",1,"leer")),"otro_tenant":dto(obtener("ana","B",1,"leer")),
      "acl":dto(obtener("leo","A",2,"leer")),"lector_escribe":dto(obtener("leo","A",1,"editar"))}
if __name__=="__main__":print(ejemplo())
