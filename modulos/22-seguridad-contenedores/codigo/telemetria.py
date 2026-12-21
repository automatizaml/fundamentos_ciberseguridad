"""Proyección y correlación de eventos de contenedor ficticios."""
def project(events,release):
    out=[]
    for e in events:
        if e.get("release")!=release or e.get("service") not in {"api","worker","db"} or e.get("status") not in {"ok","error"} or type(e.get("ts"))!=int or e["ts"]<0:continue
        out.append({k:e[k] for k in ("service","status","ts","release")})
    return sorted(out,key=lambda e:e["ts"])
def demo():
    e=[{"release":"d1","service":"api","status":"ok","ts":1,"message":"fixture omitido"},{"release":"d1","service":"worker","status":"error","ts":2},{"release":"d2","service":"db","status":"error","ts":3}]
    r=project(e,"d1");return {"eventos":len(r),"errores":sum(x["status"]=="error" for x in r),"contenido_omitido":all("message" not in x for x in r)}
if __name__=="__main__":print(demo())
