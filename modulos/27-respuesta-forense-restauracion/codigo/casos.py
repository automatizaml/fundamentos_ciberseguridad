"""Estado y control de versiones, no caso de producción."""
NEXT={"OPEN":{"TRIAGED"},"TRIAGED":{"INVESTIGATING"},"INVESTIGATING":{"CONTAINMENT_REVIEW"},"CONTAINMENT_REVIEW":{"RECOVERY_REVIEW","INVESTIGATING"},"RECOVERY_REVIEW":{"MONITORING","INVESTIGATING"},"MONITORING":{"CLOSED","INVESTIGATING"},"CLOSED":{"INVESTIGATING"}}
def transition(record,target,expected_version,evidence,reviewer):
    if record["version"]!=expected_version: return dict(record), "STALE"
    if target not in NEXT.get(record["state"],set()): return dict(record),"INVALID"
    if not evidence or not reviewer: return dict(record),"REVIEW_REQUIRED"
    return dict(record,state=target,version=expected_version+1,last_evidence=evidence,reviewer=reviewer),"UPDATED"
