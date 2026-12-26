"""Salud agente: heartbeat, eventos canarios, política y versión esperada."""
def check(now,heartbeat,probe,policy,expected,max_lag):
    if max_lag<=0 or any(x is not None and x>now for x in (heartbeat,probe)):raise ValueError("time")
    if heartbeat is None or now-heartbeat>max_lag:return "OFFLINE"
    if policy!=expected:return "POLICY_DRIFT"
    if probe is None or now-probe>max_lag:return "BLIND"
    return "OK"
def demo():return {"healthy":check(100,98,96,"v2","v2",10),"blind":check(100,99,80,"v2","v2",10),"drift":check(100,99,98,"v1","v2",10)}
if __name__=="__main__":print(demo())
