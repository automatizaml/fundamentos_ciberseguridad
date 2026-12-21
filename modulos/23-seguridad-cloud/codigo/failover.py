"""Selección de réplica acotada; no cambia DNS, DB ni infraestructura."""
def choose(replicas,rpo):
    eligible=[r for r in replicas if r["healthy"] is True and r["lag"]<=rpo and r["fenced"] is True and r["verified"] is True]
    eligible.sort(key=lambda r:(r["lag"],r["id"]))
    return eligible[0]["id"] if eligible else None
def demo():
    a=[{"id":"r1","healthy":True,"lag":20,"fenced":False,"verified":True},{"id":"r2","healthy":True,"lag":25,"fenced":True,"verified":True}]
    return {"replica":choose(a,30),"rpo_10":choose(a,10),"sin_fence":choose(a[:1],30)}
if __name__=="__main__":print(demo())
