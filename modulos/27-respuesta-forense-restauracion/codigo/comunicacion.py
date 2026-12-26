"""Resumen de aula separado de hechos, hipótesis, acciones y desconocidos."""
def summarize(case,facts,hypotheses,unknowns,actions):
    if not case or any(not x.get("evidence") for x in facts): raise ValueError("evidence required")
    return {"case":case,"facts":list(facts),"hypotheses":list(hypotheses),"unknowns":list(unknowns),"actions_proposed":list(actions),"status":"DRAFT_REVIEW"}
