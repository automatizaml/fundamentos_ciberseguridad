"""Deltas de métricas agregadas SQL: sin consultar DB externa ni registrar SQL."""
def delta(a,b,sec):
    if sec<=0 or min(a+b)<0:raise ValueError("rango")
    if any(y<x for x,y in zip(a,b)):return {"status":"RESET"}
    calls,ms,rows=(y-x for x,y in zip(a,b))
    return {"status":"OK","calls_s":calls/sec,"mean_ms":ms/calls if calls else None,"rows":rows}
def demo():return {"actual":delta((100,5000,200),(120,6600,230),10),"reset":delta((100,5000,200),(1,4,0),10)}
if __name__=="__main__":print(demo())
