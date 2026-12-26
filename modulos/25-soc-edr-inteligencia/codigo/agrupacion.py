"""Agrupa alertas sintéticas por tenant+activo+hipótesis de investigación."""
def group(alerts):
    result={}
    known={}
    for a in alerts:
        key=(a["tenant"],a["asset"],a["hypothesis"]);ident=(a["source"],a["id"])
        if ident in known:
            if known[ident]!=a:raise ValueError("conflict")
            continue
        known[ident]=a.copy();result.setdefault(key,[]).append(a["id"])
    return {"|".join(k):sorted(v) for k,v in result.items()}
A=dict(id="1",source="sensor",tenant="ta",asset="h1",hypothesis="policy")
def demo():return group([A,A.copy(),A|{"id":"2"},A|{"id":"3","tenant":"tb"}])
if __name__=="__main__":print(demo())
