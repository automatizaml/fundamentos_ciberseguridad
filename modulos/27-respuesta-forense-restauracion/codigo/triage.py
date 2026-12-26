"""Modelo explícito de prioridad, no diagnóstico automático."""
def prioritize(impact,confidence,visibility):
    if impact not in {"critical","high","medium","low","unknown"} or confidence not in {"confirmed","credible","weak","unknown"} or visibility not in {"known","gap"}: raise ValueError("classification")
    if impact=="critical" and confidence in {"confirmed","credible"}: priority="P1"
    elif impact in {"critical","high","unknown"} or confidence=="confirmed": priority="P2"
    elif confidence=="credible": priority="P3"
    else: priority="P4"
    return {"priority":priority,"status":"INCIDENT" if confidence=="confirmed" else "REVIEW","visibility":visibility}
