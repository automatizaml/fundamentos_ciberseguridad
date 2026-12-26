"""Une alertas host y red por binding aprobado, ventana y tenant; no causalidad."""
def join(host,net,bindings,seconds):
    if seconds<0: raise ValueError("window")
    result=[]
    for h in host:
        for n in net:
            if h["tenant"]==n["tenant"] and bindings.get((n["tenant"],n["sensor"],n["ip"]))==h["asset"] and abs(h["t"]-n["t"])<=seconds:
                result.append((h["id"],n["id"]))
    return result
