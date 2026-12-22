"""Procesa JSON de acceso sintético con ruta normalizada; no URL real."""
import json,math
def parse(line):
    d=json.loads(line)
    if set(d)!={"route","status","request_time","upstream_time"} or d["route"] not in {"/documents/:id","/health","/query"}:raise ValueError("esquema")
    s=d["status"];t=d["request_time"];u=d["upstream_time"]
    if type(s)!=int or not 100<=s<=599 or type(t) not in (int,float) or not math.isfinite(t) or t<0:raise ValueError("valor")
    if u is not None and (type(u) not in (int,float) or not math.isfinite(u) or u<0):raise ValueError("upstream")
    return {"route":d["route"],"class":f"{s//100}xx","total_ms":round(t*1000,2),"upstream_ms":None if u is None else round(u*1000,2)}
LINE='{"route":"/query","status":504,"request_time":0.9,"upstream_time":0.8}'
def demo():return parse(LINE)
if __name__=="__main__":print(demo())
