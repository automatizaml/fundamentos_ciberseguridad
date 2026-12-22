"""Buckets acumulativos clásicos y aproximación lineal cuantiles finitos."""
import math
def buckets(values,bounds):
    if not bounds or sorted(set(bounds))!=bounds or not all(math.isfinite(b) and b>0 for b in bounds) or any(v<0 or not math.isfinite(v) for v in values):raise ValueError("dominio")
    return [(b,sum(v<=b for v in values)) for b in bounds]+[(math.inf,len(values))]
def quantile(q,bs):
    if not 0<=q<=1 or not bs or bs[-1][0]!=math.inf or bs[-1][1]<=0:raise ValueError("dominio")
    if any(b1<=b0 or n1<n0 for (b0,n0),(b1,n1) in zip(bs,bs[1:])):raise ValueError("orden/cuenta")
    rank=q*bs[-1][1];lo=0;prev=0
    for hi,n in bs:
        if n>=rank and n>prev:
            if hi==math.inf:return None # no extrapolar cola infinita
            return lo+(hi-lo)*(rank-prev)/(n-prev)
        lo,prev=hi,n
    return None
def demo():
    b=buckets([.05,.08,.12,.18,.3], [.1,.2,.5])
    return {"buckets":[(str(x),y) for x,y in b],"p80":round(quantile(.8,b),3)}
if __name__=="__main__":print(demo())
