"""Atenuación de autoridad en llamada de servicio: no token exchange real."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Concesion:
    sujeto:str
    actor:str
    tenant:str
    audiencia:str
    scopes:frozenset[str]
    exp:int
def delegar(c,actor,tenant,audiencia,pedido,permitidos,ahora,exp):
    if c.tenant!=tenant or c.exp<=ahora or audiencia!="rag-index" or c.audiencia!="portal-api":return None
    scopes=c.scopes&frozenset(pedido)&frozenset(permitidos)
    if not scopes or exp<=ahora:return None
    return Concesion(c.sujeto,actor,tenant,audiencia,scopes,min(c.exp,exp))
def demo():
    p=Concesion("u1","portal","A","portal-api",frozenset({"rag:read","doc:edit"}),100)
    d=delegar(p,"retriever","A","rag-index",{"rag:read","doc:edit"},{"rag:read"},10,200)
    return {"scope":sorted(d.scopes),"exp":d.exp,"actor":d.actor,
            "otro_tenant":delegar(p,"retriever","B","rag-index",{"rag:read"},{"rag:read"},10,20) is None}
if __name__=="__main__":print(demo())
