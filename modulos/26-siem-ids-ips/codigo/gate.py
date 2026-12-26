import json
from pathlib import Path
from demo import DEMOS
ROOT=Path(__file__).resolve().parents[1]
# Criterios explícitos. Gate complementa, no sustituye suite.
EXPECTED={
 "eventos":lambda x:x["same_id"] and not x["same_hash"],
 "ingesta":lambda x:len(x[0])==1 and len(x[1])==2,
 "almacen":lambda x:x["states"]==["INSERTED","DUPLICATE","CONFLICT"] and x["b"]==0,
 "cola":lambda x:x[-1]=={"pending":0,"lost":4,"processed":5},
 "capacidad":lambda x:abs(x["provisioned_gb"]-388.8)<1e-6,
 "tiempo":lambda x:x["state"]=="LATE",
 "mapping":lambda x:x is True,
 "retencion":lambda x:x==["HOLD","VERIFY_BACKUP","REVIEW_DELETE"],
 "decodificador":lambda x:x[0]["actor"]=="aula" and x[1] is None,
 "reglas":lambda x:x[0]["id"]==100260 and x[1] is None,
 "ventanas":lambda x:len(x["window20"])==1 and not x["window19"],
 "fim":lambda x:x=={"new":["c"],"missing":["b"],"changed":["a"]},
 "salud":lambda x:x==["UNKNOWN","BLIND","HEARTBEAT_OK","CLOCK_REVIEW"],
 "pcap_aula":lambda x:x==["LAB26-CANARY","LAB26-CONTROL"],
 "eve":lambda x:x["key"][-1]=="9007199254740993" and x["action"]=="allowed",
 "flujo":lambda x:x["same"],
 "firma":lambda x:x==[True,False],
 "threshold":lambda x:x==[True,True,False,True],
 "perdidas":lambda x:x["delta"]["n"]==5 and x["reset"] is None and abs(x["ratio"]-.1)<1e-10,
 "cobertura":lambda x:x["net"]=="BLIND" and x["db"]=="UNKNOWN",
 "correlacion":lambda x:len(x["same"])==1 and not x["other"],
 "acceso":lambda x:x==[{"tenant":"a","id":"1"}],
 "privacidad":lambda x:"document" not in x,
 "medicion":lambda x:x["recall"]==.5 and x["unknown"]==1,
 "replay":lambda x:x==([2],2),
 "snapshot":lambda x:x["integrity"] and x["rows"]==[(42,)],
 "ips":lambda x:x==["IDS_ONLY","HOLD","REVIEW_ONLY"],
 "release":lambda x:x==["HOLD","STAGING_CANDIDATE"],
 "alertas":lambda x:len(x)==2 and all(v["ids"]==["e1"] for v in x),
 "controles":lambda x:x=={"a":"PASS","b":"FAIL","c":"UNKNOWN"},
 "topologia":lambda x:x["unexpected"]==["public-index"] and x["missing"]==["manager-indexer"],
 "bulk":lambda x:x=={"ok":["a"],"retry":["b"],"reject":["c"]},
 "integrador":lambda x:x["counts"]=={"INSERTED":5,"DUPLICATE":1,"CONFLICT":1,"REJECTED":2} and x["tenant_a_rows"]==4
}
PENDING=(ROOT/"fixtures/staging-ids.txt").read_text().split()
def run():
    checks={}
    for k,f in EXPECTED.items():
        try: checks[k]="PASA_LOCAL" if f(DEMOS[k]()) else "FALLA"
        except Exception: checks[k]="FALLA"
    checks.update({k:"NO_EJECUTADO" for k in PENDING})
    return {"gate":"PENDIENTE","local":sum(x=="PASA_LOCAL" for x in checks.values()),"total":len(checks),"checks":checks}
if __name__=="__main__": print(json.dumps(run(),sort_keys=True,indent=2))
