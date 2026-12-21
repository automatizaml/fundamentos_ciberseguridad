"""Modelo de object storage: prefijo exacto tenant, deny público, versión."""
def decide(actor,tenant,key,operation,public=False):
    if public or operation!="get" or actor!="api-"+tenant or tenant not in {"a","b"}:return False
    return key in {tenant+"/doc-1",tenant+"/doc-2"}
def demo():return {"a":decide("api-a","a","a/doc-1","get"),"cruce":decide("api-a","a","b/doc-1","get"),"publico":decide("api-a","a","a/doc-1","get",True)}
if __name__=="__main__":print(demo())
