"""Inventario sintético con estructura CycloneDX-like, no SBOM certificada."""
def validate(components,edges):
    ids=[c["bom-ref"] for c in components]
    if len(set(ids))!=len(ids) or any(not c.get("version") for c in components):raise ValueError("identidad/version")
    if any(a not in ids or b not in ids for a,b in edges):raise ValueError("arista")
    return set(ids)
def delta(old,new):
    a={c["bom-ref"]:c["version"] for c in old};b={c["bom-ref"]:c["version"] for c in new}
    return {"agregados":sorted(b.keys()-a.keys()),"quitados":sorted(a.keys()-b.keys()),"cambiados":sorted(k for k in a.keys()&b.keys() if a[k]!=b[k])}
def demo():
    a=[{"bom-ref":"api","version":"1"},{"bom-ref":"lib","version":"1"}];b=[{"bom-ref":"api","version":"2"},{"bom-ref":"lib","version":"1"},{"bom-ref":"json","version":"1"}]
    return {"validos":len(validate(b,[("api","lib"),("api","json")])),**delta(a,b)}
if __name__=="__main__":print(demo())
