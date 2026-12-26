"""Grafo de procesos sintéticos, ID host+boot+GUID; nunca lee procesos reales."""
BASE=[dict(host="h1",boot="b1",id="p1",parent=None,pid=10,start=1,kind="service"),dict(host="h1",boot="b1",id="p2",parent="p1",pid=11,start=2,kind="worker"),dict(host="h1",boot="b1",id="p3",parent="p2",pid=10,start=9,kind="helper")]
def lineage(rows,host,boot,id):
    idx={(r["host"],r["boot"],r["id"]):r for r in rows}
    if len(idx)!=len(rows):raise ValueError("duplicate")
    out=[];seen=set()
    while id is not None:
        key=(host,boot,id)
        if key in seen:raise ValueError("cycle")
        if key not in idx:return {"chain":out,"complete":False}
        seen.add(key);r=idx[key];out.append(r["kind"]);parent=r["parent"]
        if parent is not None and (host,boot,parent) in idx and idx[(host,boot,parent)]["start"]>r["start"]:raise ValueError("time")
        id=parent
    return {"chain":out,"complete":True}
def demo():return {"lineage":lineage(BASE,"h1","b1","p3"),"missing":lineage(BASE[1:],"h1","b1","p3"),"other_boot":lineage(BASE,"h1","b2","p3")}
if __name__=="__main__":print(demo())
