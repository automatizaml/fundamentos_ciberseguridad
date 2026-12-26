"""Expediente de aula reproducible: sin red, fuentes o servicios reales."""
from pathlib import Path
import json,sqlite3
from contextlib import closing
import eventos,timeline,correlacion,huella,hipotesis,triage,backup_sqlite,servicio,privacidad
ROOT=Path(__file__).resolve().parents[1]/"fixtures"
def run():
    b=json.loads((ROOT/"bindings.json").read_text()); good=[]; rejected=0
    for line in (ROOT/"incidente.jsonl").read_text().splitlines():
        try:
            row=json.loads(line); good.append(eventos.project(row["event"],b[row["channel"]]))
        except (KeyError,ValueError,TypeError):
            rejected+=1
    merged=timeline.merge(good); rows=merged["events"]
    candidate=correlacion.join([e for e in rows if e["source"]=="proxy"],[e for e in rows if e["source"]=="app"],5)
    with closing(sqlite3.connect(":memory:")) as src,closing(sqlite3.connect(":memory:")) as dst:
        backup_sqlite.init(src); expected=src.execute("SELECT tenant,id,status FROM documents").fetchall()
        backup_sqlite.backup(src,dst); recovered=backup_sqlite.verify(dst,expected)
    return {"inputs":len(good)+rejected,"new":len(rows),"duplicate":merged["duplicate"],"conflict":len(merged["conflicts"]),"rejected":rejected,
            "tenant_a":sum(e["tenant"]=="a" for e in rows),"associations":len(candidate),"hypothesis":hipotesis.assess(["deny","impact"],{"deny":"SUPPORT"})["status"],
            "triage":triage.prioritize("high","credible","gap"),"restore":recovered,
            "recovery":servicio.gate({"integrity":recovered["same"],"functional":True})["state"]}
if __name__=="__main__": print(json.dumps(run(),indent=2,sort_keys=True))
