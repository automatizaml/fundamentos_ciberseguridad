"""Decisión de diseño; nunca cambia estado de red."""
def proposal(inline,fail_policy,tested,owner,rollback,coverage):
    if fail_policy not in {"open","closed"}: raise ValueError("policy")
    if not inline: return "IDS_ONLY"
    if not all((tested,owner,rollback,coverage)): return "HOLD"
    return "REVIEW_ONLY"
