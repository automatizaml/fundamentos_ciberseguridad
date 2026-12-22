"""Heartbeat de colector y prueba de entrega end-to-end con eventos de aula."""
def check(now,heart,probe,limit):
    if limit<=0 or any(t is not None and t>now for t in (heart,probe)):raise ValueError("tiempo")
    if heart is None or now-heart>limit:return "COLLECTOR_STALE"
    if probe is None or now-probe>limit:return "PIPELINE_STALE"
    return "OK"
def demo():return {"ok":check(100,98,96,10),"collector":check(100,80,96,10),"pipeline":check(100,99,70,10)}
if __name__=="__main__":print(demo())
