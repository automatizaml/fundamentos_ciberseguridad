"""Simulación determinista de buffer y pérdida (no benchmark)."""
def run(arrivals,capacity,service):
    if min(capacity,service)<0 or any(x<0 for x in arrivals): raise ValueError("negative")
    q=lost=done=0; trace=[]
    for n in arrivals:
        accepted=min(n,capacity-q); lost+=n-accepted
        q+=accepted; drained=min(q,service); q-=drained; done+=drained
        trace.append(dict(pending=q,lost=lost,processed=done))
    assert sum(arrivals)==q+lost+done
    return trace
