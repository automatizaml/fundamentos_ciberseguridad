"""Recepciones de observación S3 y salud por tenant. No repara, no elimina ni amplía retención.
HMAC local + ancla SHA externa; no es firma del proveedor ni registro previo a la primera observación.
"""
import hmac
from datetime import datetime,timezone
from .archive_tiers import require,integer,hexstr,strict_json,ArchiveError
from cryptography.exceptions import InvalidTag
import zlib
from .crypto import canonical,sha,mac
from .custody import Unavailable,ReplicaStore,Absent
from .custody_binding import enforce,binding
from .history import checked,decoded,verify_locators,snapshot,counts
from .history_keys import enforce as enforce_key,generation
from .history_schema import TENANTS,policy

WARN_SECONDS=6*3600
REPORT_CAP=128
UI_CAP=4
MAX_REPORT=1024*1024
LABELS=("a","b")
def scan(c,s,t,store,key,limit=UI_CAP,now=None,*,batch_ids=None):
    """Caller owns read snapshot and tenant scope. Always check both replicas independently."""
    require(t in TENANTS and integer(limit,1,REPORT_CAP),"RESILIENCE_LIMIT")
    enforce(c,store);enforce_key(c,key)
    p=policy(c,t);require(p is not None,"RESILIENCE_INACTIVE")
    require(counts(c,t,p)["reconciled"],"RESILIENCE_COUNTER")
    require(isinstance(store,ReplicaStore) and all(hasattr(x,"observe") for x in (store.primary,store.secondary)),"RESILIENCE_S3_ONLY")
    now=int(datetime.now(timezone.utc).timestamp()) if now is None else now
    require(integer(now,0,4102444800),"RESILIENCE_CLOCK")
    n=c.one("SELECT count(*) n FROM history_batch WHERE tenant=? AND state='committed'",(t,))["n"]
    if batch_ids is None:
        rows=c.all("SELECT * FROM history_batch WHERE tenant=? AND state='committed' ORDER BY committed DESC,batch_id LIMIT ?",(t,limit))
    else:
        require(isinstance(batch_ids,list) and 0<len(batch_ids)<=limit
                and all(hexstr(b,64) for b in batch_ids)
                and len(set(batch_ids))==len(batch_ids),"RESILIENCE_PAGE")
        rows=[c.one("SELECT * FROM history_batch WHERE tenant=? AND state='committed' AND batch_id=?",
                    (t,b)) for b in batch_ids]
    records=[];unreadable=0;status={label:{k:0 for k in ("ok","expiring","unavailable","hold")} for label in LABELS}
    min_until=None;key_counts={}
    for r in rows:
        b=checked(s,t,r);bid=b["batch_id"];entry={"batch":bid,"rows":b["row_count"],"sha256":b["cipher_sha"],"replicas":{}}
        observed=[]
        for label,replica in zip(LABELS,(store.primary,store.secondary)):
            try:
                blob,receipt=replica.observe(t,bid)
                require(isinstance(receipt,dict) and set(receipt)=={"version_id","retain_until","sha256","bytes"}
                        and isinstance(receipt["version_id"],str) and 1<=len(receipt["version_id"])<=1024
                        and receipt["version_id"]!="null" and integer(receipt["retain_until"],now+60,now+8*86400)
                        and receipt["sha256"]==sha(blob)==b["cipher_sha"] and receipt["bytes"]==len(blob),"RECEIPT_SHAPE")
                plain=decoded(s,t,b,blob,key);verify_locators(c,t,b,plain)
                state="expiring" if receipt["retain_until"]-now<=WARN_SECONDS else "ok"
                gen=generation(blob)
                observed.append(gen)
                min_until=receipt["retain_until"] if min_until is None else min(min_until,receipt["retain_until"])
                entry["replicas"][label]={"state":state,**receipt}
            except Unavailable:
                state="unavailable";entry["replicas"][label]={"state":state}
            except (ValueError,TypeError,KeyError,OSError,InvalidTag,zlib.error):
                state="hold";entry["replicas"][label]={"state":state}
            status[label][state]+=1
        if not observed:unreadable+=1
        if observed:
            require(len(set(observed))==1,"RECEIPT_GENERATION")
            entry["generation"]=observed[0]
            g=str(observed[0]);key_counts[g]=key_counts.get(g,0)+1
        records.append(entry)
    bad=sum(v["hold"] for v in status.values());down=sum(v["unavailable"] for v in status.values())
    warn=sum(v["expiring"] for v in status.values())
    state="HOLD" if bad or unreadable else ("DEGRADED" if down else ("EXPIRING" if warn else ("EMPTY" if n==0 else "OBSERVED")))
    return {"tenant":t,"binding":binding(c),"at":now,"total_batches":n,"scanned":len(records),"complete":n==len(records),
            "state":state,"replicas":status,"earliest_retention":min_until,"key_generations":key_counts,
            "pending":counts(c,t,p)["pending"],"records":records}

def report(s,t,store,key):
    with s.db.tx() as c:
        snapshot(c);s.ready(c);c.tenant(t)
        x=scan(c,s,t,store,key,REPORT_CAP)
        require(x["complete"] and x["state"] in ("OBSERVED","EXPIRING","EMPTY"),"RECEIPT_INCOMPLETE")
        # Exact inventory counts and verified rows; report anchored by independent custodian.
        require(sum(e["rows"] for e in x["records"])==counts(c,t,policy(c,t))["indexed"],"RECEIPT_INDEX_COUNT")
    payload={"version":1,**x}
    blob=canonical({"report":payload,"tag":mac(bytes.fromhex(s.keys["audit"]),["lab32/resilience/v1",payload])})
    require(len(blob)<=MAX_REPORT,"RECEIPT_BOUND")
    return blob,sha(blob)

def parse(blob,anchor,audit):
    require(isinstance(blob,bytes) and len(blob)<=MAX_REPORT and hexstr(anchor,64) and hmac.compare_digest(sha(blob),anchor),"RECEIPT_ANCHOR")
    x=strict_json(blob);require(isinstance(x,dict) and set(x)=={"report","tag"} and isinstance(x["report"],dict)
        and x["report"].get("version")==1 and hexstr(x["tag"],64)
        and hmac.compare_digest(x["tag"],mac(bytes.fromhex(audit),["lab32/resilience/v1",x["report"]])),"RECEIPT_TAG")
    p=x["report"];require(p["complete"] and p["state"] in ("OBSERVED","EXPIRING","EMPTY"),"RECEIPT_INCOMPLETE")
    return p

def compare(previous,current):
    """No disappearance, version drift or shortened retention accepted. New objects may appear."""
    require(previous["tenant"]==current["tenant"] and previous["binding"]==current["binding"]
        and previous["at"]<=current["at"] and previous["complete"] and current["complete"],"RECEIPT_SCOPE")
    old={r["batch"]:r for r in previous["records"]};new={r["batch"]:r for r in current["records"]}
    require(set(old)<=set(new),"RECEIPT_DISAPPEARED")
    for bid,a in old.items():
        b=new[bid]
        require(all(a[k]==b[k] for k in ("rows","sha256","generation")),"RECEIPT_CHANGED")
        for label in LABELS:
            x=a["replicas"][label];y=b["replicas"][label]
            require(x["version_id"]==y["version_id"] and x["sha256"]==y["sha256"]
                    and x["bytes"]==y["bytes"] and x["retain_until"]<=y["retain_until"],"RECEIPT_VERSION_DRIFT")
    return {"previous":len(old),"current":len(new),"new_batches":len(new)-len(old)}
