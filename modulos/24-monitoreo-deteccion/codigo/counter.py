"""Diferencia de contador con reset observado; NO implementa extrapolación PromQL."""
import math
def observed(samples):
    if len(samples)<2 or any(not math.isfinite(t) or not math.isfinite(v) or v<0 for t,v in samples):raise ValueError("muestras")
    total=0;resets=0
    for (t0,x),(t1,y) in zip(samples,samples[1:]):
        if t1<=t0:raise ValueError("orden")
        if y<x:total+=y;resets+=1
        else:total+=y-x
    return {"increase_observed":total,"rate_observed":total/(samples[-1][0]-samples[0][0]),"resets":resets}
def demo():return observed([(0,10),(10,30),(20,2),(30,12)])
if __name__=="__main__":print(demo())
