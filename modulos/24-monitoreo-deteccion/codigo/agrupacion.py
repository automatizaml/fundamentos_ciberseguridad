"""Agrupación e inhibición acotada por entorno; no replica Alertmanager."""
def route(alerts,maintenance):
    active={(a["env"],a["service"]) for a in alerts if a["name"]=="ServiceDown"}
    groups={}; suppressed=[]
    for a in alerts:
        key=(a["env"],a["service"])
        if key in maintenance or (a["name"]=="Latency" and key in active):
            suppressed.append(a["id"]);continue
        groups.setdefault(key,[]).append(a["id"])
    return {"groups":{"|".join(k):sorted(v) for k,v in groups.items()},"suppressed":sorted(suppressed)}
def demo():
    a=[dict(id="1",env="prod",service="api",name="ServiceDown"),dict(id="2",env="prod",service="api",name="Latency"),dict(id="3",env="dev",service="api",name="Latency")]
    return route(a,set())
if __name__=="__main__":print(demo())
