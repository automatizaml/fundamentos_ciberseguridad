"""Tiempos de etapas y percentil nearest-rank; datos sintéticos en minutos."""
import math
def elapsed(start,end):
    if not math.isfinite(start) or not math.isfinite(end) or end<start:raise ValueError("time")
    return end-start
def percentile(values,q):
    if not 0<q<=1 or any(not math.isfinite(v) or v<0 for v in values):raise ValueError("domain")
    return sorted(values)[math.ceil(q*len(values))-1] if values else None
def demo():return {"detect":elapsed(0,12),"ack":elapsed(12,17),"contain":elapsed(12,42),"p95":percentile([2,3,5,50],.95),"empty":percentile([],.95)}
if __name__=="__main__":print(demo())
