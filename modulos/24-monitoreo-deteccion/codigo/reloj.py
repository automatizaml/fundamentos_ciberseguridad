"""Orden parcial y latencia con incertidumbre; no configurar NTP."""
from datetime import datetime,timezone,timedelta
def utc(s):
    d=datetime.fromisoformat(s.replace("Z","+00:00"))
    if d.tzinfo is None: raise ValueError("zona requerida")
    return d.astimezone(timezone.utc)
def interval(t,offset_ms,error_ms):
    if error_ms<0: raise ValueError("incertidumbre")
    c=utc(t)-timedelta(milliseconds=offset_ms)
    return c-timedelta(milliseconds=error_ms),c+timedelta(milliseconds=error_ms)
def relation(a,b):
    if a[1]<b[0]:return "A_ANTES"
    if b[1]<a[0]:return "B_ANTES"
    return "INDETERMINADO"
def demo():
    a=interval("2026-12-22T10:00:00.100Z",100,50)
    b=interval("2026-12-22T07:00:00.080-03:00",0,50)
    return {"utc":utc("2026-12-22T07:00:00-03:00").isoformat(),"orden":relation(a,b)}
if __name__=="__main__":print(demo())
