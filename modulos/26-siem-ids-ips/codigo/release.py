"""Gate de cambio de un ruleset; no despliegue."""
def release(old,new,positive,negative,approval,rollback):
    if new<=old: return "INVALID_REVISION"
    if not (positive and negative and approval and rollback): return "HOLD"
    return "STAGING_CANDIDATE"
