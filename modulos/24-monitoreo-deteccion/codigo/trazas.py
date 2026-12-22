"""Grafo de spans sintéticos: valida parent/trace, duración y ciclos."""
def check(spans):
    idx={s["id"]:s for s in spans}
    if len(idx)!=len(spans):raise ValueError("duplicado")
    roots=0
    for s in spans:
        if s["end"]<s["start"]:raise ValueError("duración")
        seen={s["id"]};p=s["parent"]
        if p is None:roots+=1
        while p is not None:
            if p in seen or p not in idx or idx[p]["trace"]!=s["trace"]:raise ValueError("grafo")
            seen.add(p);p=idx[p]["parent"]
    if roots!=1:raise ValueError("root")
    return {"duration_ms":max(s["end"] for s in spans)-min(s["start"] for s in spans),"spans":len(spans)}
SPANS=[dict(id="r",parent=None,trace="t",start=0,end=120),dict(id="a",parent="r",trace="t",start=10,end=90),dict(id="b",parent="r",trace="t",start=30,end=100)]
def demo():return check(SPANS)
if __name__=="__main__":print(demo())
