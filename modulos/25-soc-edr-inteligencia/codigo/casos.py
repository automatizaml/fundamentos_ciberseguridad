"""Estados de expediente; cierre exige evidencia y revisor distinto."""
TRANS={"NEW":{"TRIAGE"},"TRIAGE":{"INVESTIGATING","DISMISSED"},"INVESTIGATING":{"CONTAINMENT_PROPOSED","RESOLVED","DISMISSED"},"CONTAINMENT_PROPOSED":{"INVESTIGATING","RESOLVED"},"RESOLVED":{"CLOSED","INVESTIGATING"},"DISMISSED":{"CLOSED","INVESTIGATING"},"CLOSED":{"INVESTIGATING"}}
def transition(state,target,actor,reviewer=None,evidence=()):
    if target not in TRANS.get(state,set()):return "INVALID_TRANSITION"
    if target in {"CLOSED","DISMISSED"} and (not evidence or not reviewer or reviewer==actor):return "REVIEW_REQUIRED"
    return target
def demo():
    return {"triage":transition("NEW","TRIAGE","analyst-a"),"skip":transition("NEW","CLOSED","analyst-a"),"missing":transition("RESOLVED","CLOSED","analyst-a"),"closed":transition("RESOLVED","CLOSED","analyst-a","reviewer-b",("ev-1",))}
if __name__=="__main__":print(demo())
