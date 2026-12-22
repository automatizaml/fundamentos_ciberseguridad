"""Detecta fallos seguidos de éxito en eventos ficticios, por tenant+actor."""
def detect(events,window=300,minimum=3):
    if window<=0 or minimum<1:raise ValueError("umbral")
    state={};alerts=[]
    for e in sorted(events,key=lambda x:x["t"]):
        k=(e["tenant"],e["actor"]);q=state.setdefault(k,[])
        q[:]=[t for t in q if e["t"]-t<=window]
        if e["outcome"]=="denied":q.append(e["t"])
        elif e["outcome"]=="success":
            if len(q)>=minimum:alerts.append({"tenant":k[0],"actor":k[1],"failures":len(q),"t":e["t"]})
            q.clear()
        else:raise ValueError("resultado")
    return alerts
EVENTS=[dict(t=t,tenant="tenant-a",actor="actor-a",outcome=o) for t,o in [(0,"denied"),(60,"denied"),(120,"denied"),(200,"success")]]
def demo():return {"alerts":detect(EVENTS),"few":detect(EVENTS[1:]),"expired":detect(EVENTS,window=20)}
if __name__=="__main__":print(demo())
