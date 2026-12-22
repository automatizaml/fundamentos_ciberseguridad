"""Presupuesto de volumen: unidades decimales, estimaciones no facturas."""
import math
def estimate(eps,bytes_event,days,compression,replicas):
    if min(eps,bytes_event,days)<0 or not 0<compression<=1 or type(replicas)!=int or replicas<1:raise ValueError("rango")
    raw=eps*bytes_event*86400*days
    return {"raw_gb":raw/1e9,"stored_gb":raw*compression*replicas/1e9}
def demo():return estimate(100,500,30,.4,2)
if __name__=="__main__":print(demo())
