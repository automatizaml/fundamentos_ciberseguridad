"""N eventos distintos por tenant, actor y ventana deslizante."""
def correlate(events,n,seconds):
    if n<1 or seconds<0: raise ValueError("policy")
    seen=set(); groups={}; hits=[]
    for e in sorted(events,key=lambda x:(x["t"],x["id"])):
        key=(e["tenant"],e["actor"]); identity=(key,e["id"])
        if identity in seen: continue
        seen.add(identity)
        q=[x for x in groups.get(key,[]) if e["t"]-x["t"]<=seconds]
        q.append(e); groups[key]=q
        if len(q)==n: hits.append((key,e["t"],tuple(x["id"] for x in q)))
    return hits
