"""Denominadores explícitos; los casos ausentes nunca cuentan como pases."""
from collections import Counter
ESTADOS={"PASA","FALLA","BLOQUEADO","NO_EJECUTADO"}
def medir(plan,observaciones):
    plan=list(plan)
    if len(set(plan))!=len(plan):raise ValueError("plan duplicado")
    if set(observaciones)-set(plan):raise ValueError("caso ajeno")
    if set(observaciones.values())-ESTADOS:raise ValueError("estado no válido")
    c=Counter(observaciones.get(k,"NO_EJECUTADO") for k in plan)
    n=len(plan); ejecutados=c["PASA"]+c["FALLA"]
    return {"plan":n,"ejecutados":ejecutados,"pasa":c["PASA"],"falla":c["FALLA"],
            "bloqueado":c["BLOQUEADO"],"pendiente":c["NO_EJECUTADO"],
            "cobertura":ejecutados/n if n else None,
            "pasa_sobre_ejecutados":c["PASA"]/ejecutados if ejecutados else None,
            "pasa_sobre_plan":c["PASA"]/n if n else None}
def ejemplo():return medir(["a","b","c","d","e"],{"a":"PASA","b":"PASA","c":"FALLA","d":"BLOQUEADO"})
if __name__=="__main__":print(ejemplo())
