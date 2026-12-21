"""Expediente comparativo: baseline sintético, observaciones actuales reales de aula."""
import json
from pathlib import Path
from integrador import ejecutar
from retest import resolver
from cambio import puerta
FIXTURE=Path(__file__).resolve().parents[1]/"fixtures/baseline_simulado.json"
def construir():
    baseline=json.loads(FIXTURE.read_text())
    if baseline["procedencia"]!="simulado":raise ValueError("fixture histórico debe ser simulado")
    r=ejecutar()
    actuales={f["caso"]:f for f in r["casos"]}
    casos=[]
    for anterior in baseline["casos"]:
        a={**anterior,**{k:baseline[k] for k in ("revision","fixture","alcance","procedencia")}}
        b={**actuales[a["caso"]],"fixture":r["fixture"],"alcance":r["alcance"],"procedencia":"observado"}
        regresiones=[f["resultado"] for f in r["casos"] if f["caso"]!=a["caso"]]
        casos.append({"caso":a["caso"],"antes":a["procedencia"],"despues":b["procedencia"],
                      "observacion":b["observacion"],"estado":resolver(a,b,baseline["revision"],r["revision"],regresiones)})
    controles={"retest":"PENDIENTE","regresion":"PASA" if r["resumen"]["pasa"]==r["resumen"]["plan"] else "FALLA",
               "restore":"NO_EJECUTADO","revision":"BLOQUEADO","monitoreo":"NO_EJECUTADO"}
    return {"comparaciones":casos,"controles":controles,"decision":puerta(controles,r["revision"],"lab-v2"),
            "limite":"identificadores simbólicos; no aprobación, ni baseline observado ni despliegue"}
if __name__=="__main__":print(json.dumps(construir(),ensure_ascii=False,indent=2))
