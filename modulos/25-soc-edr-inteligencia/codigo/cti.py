"""Verificación de procedencia/confianza, no cálculo probabilístico de amenaza."""
def assess(source,corroborated,fresh,scope,conflict):
    if conflict:return "CONFLICT_REVIEW"
    if not scope:return "OUT_OF_SCOPE"
    if not fresh:return "STALE"
    if source=="unknown":return "UNVERIFIED"
    if source not in {"primary","secondary"}:raise ValueError("source")
    return "CORROBORATED" if corroborated and source=="primary" else "LEAD_ONLY"
def demo():return {"confirmed_source":assess("primary",True,True,True,False),"lead":assess("secondary",False,True,True,False),"stale":assess("primary",True,False,True,False),"conflict":assess("primary",True,True,True,True)}
if __name__=="__main__":print(demo())
