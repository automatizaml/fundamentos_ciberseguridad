"""Modelo fixed-window de limitación de avisos; no cambia acción IPS."""
def limit(times,max_alerts,window):
    if max_alerts<1 or window<1 or any(t<0 for t in times): raise ValueError("limit")
    counts={}; result=[]
    for t in sorted(times):
        b=t//window; counts[b]=counts.get(b,0)+1
        result.append(counts[b]<=max_alerts)
    return result
