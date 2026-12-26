"""Gate de reproducibilidad local separado de staging. No autoriza producción."""
from pathlib import Path
import json
from demo import DEMOS

ROOT=Path(__file__).resolve().parents[1]

def gate():
    saved=json.loads((ROOT/"fixtures/demos-observadas.json").read_text())
    rows=[]
    for name,fn in DEMOS.items():
        try:
            # Normalizar tuplas JSON; no convertir un error en éxito.
            observed=json.loads(json.dumps(fn(),allow_nan=False))
            state="PASA_LOCAL" if observed==saved.get(name) else "FAIL"
        except Exception:
            state="FAIL"
        rows.append({"id":name,"state":state})
    pending=[{"id":line.strip(),"state":"NO_EJECUTADO"} for line in
             (ROOT/"fixtures/staging-ids.txt").read_text().splitlines() if line.strip()]
    rows+=pending
    return {"local":sum(r["state"]=="PASA_LOCAL" for r in rows),"pending":len(pending),
            "failed":sum(r["state"]=="FAIL" for r in rows),"total":len(rows),"decision":"PENDIENTE",
            "rows":rows,"limits":"Repetición exacta de resultados de aula con misma versión; no verificación operativa."}

if __name__=="__main__": print(json.dumps(gate(),ensure_ascii=False,indent=2))
