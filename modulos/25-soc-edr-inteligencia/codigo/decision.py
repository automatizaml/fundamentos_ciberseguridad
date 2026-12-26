"""Decisión de intervención hipotética: nunca ejecuta acciones."""
def propose(scope,confidence,impact,critical,continuity,approval):
    if confidence not in {"low","medium","high"} or impact not in {"low","high"}:raise ValueError("domain")
    if not scope:return "STOP_SCOPE"
    if confidence!="high":return "COLLECT_MORE"
    if critical and not continuity:return "ESCALATE_CONTINUITY"
    if impact=="high" and not approval:return "REQUEST_APPROVAL"
    return "PROPOSAL_ONLY"
def demo():return {"uncertain":propose(True,"low","high",False,True,True),"critical":propose(True,"high","high",True,False,True),"review":propose(True,"high","high",False,True,False),"approved":propose(True,"high","high",False,True,True)}
if __name__=="__main__":print(demo())
