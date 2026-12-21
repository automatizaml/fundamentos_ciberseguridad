"""Entrega de referencia a secreto por servicio; no lee ni almacena valores."""
POLICY={"api":{"firma-db":"v2"},"worker":{"vector":"v3"}}
def authorize(s,name,version):
    return POLICY.get(s,{}).get(name)==version and version is not None
def demo():return {"actual":authorize("api","firma-db","v2"),"antigua":authorize("api","firma-db","v1"),"cruzada":authorize("worker","firma-db","v2")}
if __name__=="__main__":print(demo())
