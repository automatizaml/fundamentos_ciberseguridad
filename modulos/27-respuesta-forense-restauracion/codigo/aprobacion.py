"""Sólo propuesta; no conector ni ejecución externa."""
from utc import parse
def propose(case,tenant,target,requester,approver,expires,now,scope,rollback,dependencies):
    if tenant!=scope.get("tenant") or target not in scope.get("assets",[]): return "OUT_OF_SCOPE"
    if not case or not requester or not approver or requester==approver: return "NO_APPROVAL"
    if parse(now)>=parse(expires): return "EXPIRED"
    if not rollback or not dependencies: return "HOLD"
    return "PROPOSAL_ONLY"
