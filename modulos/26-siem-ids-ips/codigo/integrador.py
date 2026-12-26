"""Pipeline reproducible sin servicios externos. Dataset fijo del directorio fixtures."""
import json, sqlite3
from pathlib import Path
import ingesta,eventos,almacen,reglas,alertas,correlacion,eve,salud,pcap_aula,firma,medicion,capacidad
ROOT=Path(__file__).resolve().parents[1]
def run(fixtures=ROOT/"fixtures"):
    mappings=json.loads((fixtures/"bindings.json").read_text())
    events,bad=ingesta.parse((fixtures/"ingesta.jsonl").read_text().splitlines())
    conn=sqlite3.connect(":memory:"); almacen.init(conn)
    counts={"INSERTED":0,"DUPLICATE":0,"CONFLICT":0,"REJECTED":len(bad)}
    hits=[]
    for _,envelope in events:
        try:
            source=envelope["source"]; binding=mappings[envelope["channel"]]
            e=eventos.normalize(source,envelope["event"],binding,envelope["received"])
        except (KeyError,ValueError,TypeError):
            counts["REJECTED"]+=1; continue
        state=almacen.insert(conn,e); counts[state]+=1
        if state=="INSERTED" and (hit:=reglas.rule(e)):
            hits.append({"tenant":e["tenant"],"asset":e["asset"],"rule_id":hit["id"],"event_id":e["id"],"window":e["timestamp"][:16]})
    grouped=alertas.group(hits)
    q=almacen.query(conn,"a","2026-12-26T00:00:00+00:00","2026-12-27T00:00:00+00:00")
    conn.close()
    p=pcap_aula.read(pcap_aula.pcap())
    return {"counts":counts,"alerts":len(hits),"groups":len(grouped),"tenant_a_rows":len(q),
            "pcap_packets":len(p),"marker":list(map(firma.match,p)),"sensor_gap":salud.status(100,10,30,0)}
if __name__=="__main__": print(json.dumps(run(),indent=2,sort_keys=True))
