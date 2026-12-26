"""Expediente de caso hipotético, no decisión real ni acreditación."""
import json
from demo import CASE, monte_carlo, tratamiento, grafo, backlog, ejercicio, terceros, soa, trazabilidad
from continuidad import objectives
from cuantitativo import simulate, wilson

def integrate():
    m=CASE["loss_model"]
    losses=simulate(*(m[k] for k in ("rate","a","m","b","n","seed")))
    n=m["n"]; k=sum(x>m["threshold"] for x in losses)
    interval=wilson(k,n)
    tail=monte_carlo()
    if interval[0]>m["limit"]: limit_status="BREACH_MODEL"
    elif interval[1]<=m["limit"]: limit_status="BELOW_MODEL_LIMIT_ONLY"
    else: limit_status="UNCERTAIN_MC"
    results={"label":CASE["label"],"loss":tail|{"wilson_mc":interval,"limit":m["limit"],"status":limit_status},
             "treatment":tratamiento(),"critical_path":grafo(),"queue":backlog(),"continuity":objectives(**CASE["bia"]),
             "exercise":ejercicio(),"vendor":terceros(),"soa":soa(),"trace":trazabilidad()["valid"]}
    blockers=[]
    if results["exercise"]["decision"]=="HOLD": blockers.append("criterios críticos o no verificados")
    if results["continuity"]["state"]!="PASS": blockers.append("continuidad no demostrada")
    if results["vendor"]["state"]=="HOLD": blockers.append("proveedor pendiente")
    if any(results["soa"].values()): blockers.append("SoA local incompleta")
    if limit_status!="BELOW_MODEL_LIMIT_ONLY": blockers.append("límite cuantitativo requiere revisión")
    return results|{"blockers":blockers,"decision":"HOLD" if blockers else "CANDIDATO_A_REVISION",
                    "limits":"resultados de modelo y SQLite local, no producción ni certificación"}

if __name__=="__main__": print(json.dumps(integrate(),ensure_ascii=False,indent=2,allow_nan=False))
