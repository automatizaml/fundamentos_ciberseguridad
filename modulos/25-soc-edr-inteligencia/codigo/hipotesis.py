"""Etiquetado explícito de prueba favorable, contradictoria o faltante."""
def assess(signals):
    if any(v not in {"SUPPORT","CONTRADICT","UNKNOWN"} for v in signals):raise ValueError("state")
    if "CONTRADICT" in signals:return "REVIEW_CONTRADICTION"
    if "SUPPORT" in signals and "UNKNOWN" in signals:return "INCOMPLETE"
    return "SUPPORTED_NOT_CONFIRMED" if signals and all(v=="SUPPORT" for v in signals) else "UNKNOWN"
def demo():return {"incomplete":assess(["SUPPORT","UNKNOWN"]),"conflict":assess(["SUPPORT","CONTRADICT"]),"supported":assess(["SUPPORT","SUPPORT"])}
if __name__=="__main__":print(demo())
