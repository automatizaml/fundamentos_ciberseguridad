"""Evidencia por hipótesis, contradicción/ausencia separadas."""
def assess(required,observed):
    if not required: raise ValueError("criteria")
    states={k:observed.get(k,"UNKNOWN") for k in required}
    if any(v not in {"SUPPORT","CONTRADICT","UNKNOWN"} for v in states.values()): raise ValueError("observation")
    return {"states":states,"status":"REVIEW_CONTRADICTION" if "CONTRADICT" in states.values() else "SUPPORTED_CANDIDATE" if all(v=="SUPPORT" for v in states.values()) else "INSUFFICIENT"}
