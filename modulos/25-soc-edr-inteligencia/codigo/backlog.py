"""Modelo determinista de capacidad de análisis; no predicción real."""
def forecast(initial,arrivals,capacity):
    if initial<0 or len(arrivals)!=len(capacity) or any(x<0 for x in arrivals+capacity):raise ValueError("domain")
    out=[];b=initial
    for a,c in zip(arrivals,capacity):
        b=max(0,b+a-c);out.append(b)
    return out
def demo():return {"series":forecast(10,[9,12,7],[8,8,8]),"recovery":forecast(11,[3,3,3],[8,8,8])}
if __name__=="__main__":print(demo())
