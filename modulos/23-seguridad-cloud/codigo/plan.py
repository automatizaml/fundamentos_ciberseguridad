"""Analiza un plan JSON sintético cerrado, sin Terraform API ni ejecución."""
import json
def check(text):
    if len(text)>8192:raise ValueError("cuota")
    def unique(pairs):
        d={}
        for k,v in pairs:
            if k in d:raise ValueError("duplicado")
            d[k]=v
        return d
    doc=json.loads(text,object_pairs_hook=unique)
    if set(doc)!={"resource_changes"} or not isinstance(doc["resource_changes"],list):raise ValueError("perfil")
    bad=[]
    for item in doc["resource_changes"]:
        if set(item)!={"address","change"} or set(item["change"])!={"actions","after"}:raise ValueError("perfil")
        a=item["change"]["actions"];after=item["change"]["after"]
        if not isinstance(a,list) or not all(x in {"no-op","create","update","delete"} for x in a):bad.append("accion_desconocida")
        if "delete" in a:bad.append("destruccion")
        if not isinstance(after,dict) or after.get("public") is not False:bad.append("publico_o_desconocido")
        if not isinstance(after,dict) or after.get("encrypted") is not True:bad.append("cifrado_o_desconocido")
    return sorted(set(bad))
GOOD={"resource_changes":[{"address":"aula.db","change":{"actions":["update"],"after":{"public":False,"encrypted":True}}}]}
def demo():
    bad={"resource_changes":[{"address":"aula.db","change":{"actions":["delete","create"],"after":{"public":True}}}]}
    return {"bueno":check(json.dumps(GOOD)),"bloquear":check(json.dumps(bad))}
if __name__=="__main__":print(demo())
