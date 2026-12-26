"""Ensayo de regla defensiva con eventos preconstruidos y casos negativos."""
EVENTS=[dict(id="a",tenant="ta",kind="authorization",result="unexpected_allow"),dict(id="b",tenant="ta",kind="authorization",result="expected_deny"),dict(id="c",tenant="tb",kind="authorization",result="unexpected_allow"),dict(id="d",tenant="ta",kind="backup",result="unexpected_allow")]
def evaluate(events,target):
    return [e["id"] for e in events if e["tenant"]==target and e["kind"]=="authorization" and e["result"]=="unexpected_allow"]
def demo():return {"a":evaluate(EVENTS,"ta"),"b":evaluate(EVENTS,"tb"),"none":evaluate(EVENTS,"tc")}
if __name__=="__main__":print(demo())
