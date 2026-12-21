"""Intersección explícita de permisos, no comodines ni prefijos implícitos."""
POLITICAS={"portal":frozenset({"doc:read","doc:edit"}),"buscador":frozenset({"doc:read","rag:read"})}
def conceder(cliente,solicitados,consentidos,rol):
    return frozenset(solicitados)&POLITICAS.get(cliente,frozenset())&frozenset(consentidos)&frozenset(rol)
def permite(scopes,accion):return accion in scopes
def demo():
    s=conceder("portal",{"doc:read","doc:edit","doc:admin"},{"doc:read","doc:edit"},{"doc:read"})
    return {"concedidos":sorted(s),"leer":permite(s,"doc:read"),"editar":permite(s,"doc:edit")}
if __name__=="__main__":print(demo())
