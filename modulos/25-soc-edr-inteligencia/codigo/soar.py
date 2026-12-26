"""Simulador de aprobación, caducidad, idempotencia. Sin acciones reales."""
class Planner:
    def __init__(self):self.done=set()
    def plan(self,req,now):
        if req["id"] in self.done:return "DUPLICATE"
        if not req["scope"] or req["kind"]!="containment_proposal":return "DENY_SCOPE"
        if not req["requested_by"] or not req["approved_by"] or req["requested_by"]==req["approved_by"]:return "DENY_APPROVAL"
        if not req["issued"]<=now<req["expires"]:return "EXPIRED"
        if not req["rollback"] or not req["owner"]:return "DENY_RECOVERY"
        self.done.add(req["id"])
        return "RECORDED_DRY_RUN"
REQ=dict(id="r1",scope=True,kind="containment_proposal",requested_by="analyst-a",approved_by="reviewer-b",issued=1,expires=100,rollback="plan-a",owner="owner-a")
def demo():
    p=Planner();return {"allowed":p.plan(REQ,20),"replay":p.plan(REQ,21),"bad":p.plan(REQ|{"id":"r2","approved_by":"analyst-a"},20)}
if __name__=="__main__":print(demo())
