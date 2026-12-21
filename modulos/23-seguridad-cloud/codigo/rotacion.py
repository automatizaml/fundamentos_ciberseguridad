"""Máquina de estados de rotación; referencias/versiones, nunca valores."""
STATES=("current","pending","tested","switched","revoked")
def step(state,event,ok):
    rules={("current","create"):"pending",("pending","test"):"tested",("tested","switch"):"switched",("switched","revoke-old"):"revoked"}
    return rules.get((state,event),state) if ok else state
def demo():
    s="current";result=[s]
    for event in ("create","test","switch","revoke-old"):
        s=step(s,event,True);result.append(s)
    return {"secuencia":result,"no_revocar_antes":step("pending","revoke-old",True),"fallo_test":step("pending","test",False)}
if __name__=="__main__":print(demo())
