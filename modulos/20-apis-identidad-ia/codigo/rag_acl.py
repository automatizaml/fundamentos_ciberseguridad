"""Recuperación sintética: autorización previa a ranking, cita/retorno bajo ACL."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Chunk:
    id:str
    doc:int
    tenant:str
    texto:str
    sujetos:frozenset
    version:int
CHUNKS=(Chunk("a1",1,"A","contrato capacitación",frozenset({"u1"}),1),
        Chunk("a2",2,"A","contrato reservado",frozenset({"u3"}),1),
        Chunk("b1",3,"B","contrato nómina",frozenset({"u2"}),1))
def recuperar(sujeto,tenant,consulta,version,limite=2):
    if limite not in (1,2) or not isinstance(consulta,str) or len(consulta)>256:return []
    autorizados=[c for c in CHUNKS if c.tenant==tenant and sujeto in c.sujetos and c.version==version]
    palabras=set(consulta.casefold().split())
    orden=sorted(autorizados,key=lambda c:(-len(palabras&set(c.texto.casefold().split())),c.id))
    return [{"id":c.id,"texto":c.texto} for c in orden[:limite] if palabras&set(c.texto.casefold().split())]
def demo():
    return {"A":[x["id"] for x in recuperar("u1","A","contrato",1)],
            "B":[x["id"] for x in recuperar("u2","B","contrato",1)],
            "otro":recuperar("u1","B","contrato",1),"vieja_version":recuperar("u1","A","contrato",2)}
if __name__=="__main__":print(demo())
