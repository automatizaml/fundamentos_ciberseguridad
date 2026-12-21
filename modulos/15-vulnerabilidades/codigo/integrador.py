"""Cartera fija de aula, computa score base y política de decisión por separado."""
import json
from pathlib import Path
from decimal import Decimal as D
from collections import Counter
from prioridad import Caso,decidir
from cvss31 import trace,severidad
def ejecutar():
    doc=json.loads((Path(__file__).resolve().parents[1]/"fixtures/cartera.json").read_text())
    filas=doc["registros"];out=[];seen=set()
    for f in filas:
        k=(f["activo"],f["build"],f["id"])
        if k in seen:raise ValueError("duplicado")
        seen.add(k)
        c=Caso(f["id"],f["aplicabilidad"],f["impacto"],f["alcance"],f["kev"],D(f["epss"]) if f["epss"] is not None else None,f["control_verificado"],f["evidencia"])
        b=trace(f["cvss31"])["base"] if f["cvss31"] else None
        out.append({"activo":f["activo"],"id":c.id,"base":format(b,".1f") if b is not None else None,"severidad":severidad(b) if b is not None else None,"decision":decidir(c)})
    return {"corte":doc["corte"],"total":len(out),"sin_score":sum(x["base"] is None for x in out),"decisiones":dict(Counter(x["decision"] for x in out)),"filas":out}
if __name__=="__main__":print(json.dumps(ejecutar(),ensure_ascii=False,sort_keys=True))
