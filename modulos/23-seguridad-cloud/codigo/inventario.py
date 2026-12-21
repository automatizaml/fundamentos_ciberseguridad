"""Inventario y relaciones acotadas de recursos inventados."""
RES=[{"id":"api-aula","env":"prod-ficticio","owner":"equipo","kind":"vm","deps":["db-aula"]},{"id":"db-aula","env":"prod-ficticio","owner":"equipo","kind":"db","deps":[]}]
def check(resources):
    ids=[r["id"] for r in resources];bad=[]
    if len(ids)!=len(set(ids)):bad.append("identidad")
    lookup={r["id"]:r for r in resources}
    for r in resources:
        if not r.get("owner") or not r.get("env"):bad.append("metadatos")
        for d in r["deps"]:
            if d not in lookup:bad.append("dependencia")
            elif lookup[d]["env"]!=r["env"]:bad.append("cruce_entorno")
    return sorted(set(bad))
def demo():return {"base":check(RES),"sin_owner":check([RES[0]|{"owner":""},RES[1]]),"sin_db":check(RES[:1])}
if __name__=="__main__":print(demo())
