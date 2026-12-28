"""Transferencia recuperable hot → outbox → objeto sellado → índice histórico."""
import hmac
import zlib
from cryptography.exceptions import InvalidTag
from .archive_tiers import (require,integer,hexstr,ident,row_check,validate_keys,
                            unpack,strict_json,MAX_RAW,MAX_BLOB)
from .crypto import canonical,sha,seal,unseal
from .history_schema import FIELDS,TENANTS,BATCH_CAP,OUTBOX_CAP,HISTORY_CAP,present,policy
from .siem import Siem,proof,stats
from .service import deny
from .agent_client import AgentError
from .siem_model import SOURCES,CATALOG
from .history_keys import validate as validate_history_key, encrypt_history, decrypt_history, enforce as enforce_key, matches as matches_key, metadata as key_metadata

META=("tenant","batch_id","state","row_count","raw_bytes","created","committed","cipher_sha","cipher_bytes")
LOC=("event_no","asset","source","code","received")
def tagged(s,t,b):return proof(s,t,"history-batch-v1",[b[k] for k in META])
def checked(s,t,b):
    require(b is not None,"BATCH_MISSING")
    b=dict(b)
    require(b["tenant"]==t and hexstr(b["batch_id"],64) and b["state"] in ("pending","committed")
            and integer(b["row_count"],1,BATCH_CAP) and integer(b["raw_bytes"],1,MAX_RAW)
            and hexstr(b["tag"],64) and hmac.compare_digest(b["tag"],tagged(s,t,b)),"BATCH_PROOF")
    return b
def material(s,t,rows):
    rows=[row_check(s,t,{k:r[k] for k in FIELDS}) for r in rows]
    require(1<=len(rows)<=BATCH_CAP and all(a["event_no"]<b["event_no"] for a,b in zip(rows,rows[1:])),"BATCH_ORDER")
    return rows
def match(b,rows):
    raw=canonical(rows)
    require(len(rows)==b["row_count"] and len(raw)==b["raw_bytes"] and sha(raw)==b["batch_id"],"BATCH_CONTENT")
    return raw
def purpose(t,b):return "lab32/history/v1/"+t+"/"+b
def batch_rows(c,s,t,b):
    rows=material(s,t,c.all("SELECT * FROM history_outbox WHERE tenant=? AND batch_id=? ORDER BY event_no",(t,b["batch_id"])))
    match(b,rows);return rows
def decoded(s,t,b,blob,key):
    require(35<=len(blob)<=MAX_BLOB,"CIPHER_BOUND")
    if b["state"]=="committed":
        require(len(blob)==b["cipher_bytes"] and sha(blob)==b["cipher_sha"],"CIPHER_ANCHOR")
    raw=unpack(decrypt_history(key,purpose(t,b["batch_id"]),blob),b["raw_bytes"])
    rows=strict_json(raw)
    require(isinstance(rows,list) and all(isinstance(r,dict) and set(r)==set(FIELDS) for r in rows),"ROW_FIELDS")
    rows=material(s,t,rows);match(b,rows)
    return rows
def claim(s,t,store=None,key=None):
    with s.db.tx(True) as c:
        s.ready(c);c.tenant(t,True)
        if not policy(c,t):return None
        if store is not None:
            from .custody_binding import enforce
            enforce(c,store)
        if key is not None:enforce_key(c,key)
        pending=c.one("SELECT * FROM history_batch WHERE tenant=? AND state='pending'",(t,))
        if pending:
            b=checked(s,t,pending);return b,batch_rows(c,s,t,b)
        rawrows=c.all("SELECT * FROM history_outbox WHERE tenant=? AND batch_id IS NULL ORDER BY event_no LIMIT ?",(t,BATCH_CAP))
        if not rawrows:return None
        rows=material(s,t,rawrows);raw=canonical(rows)
        b=dict(zip(META,(t,sha(raw),"pending",len(rows),len(raw),s.now(),None,None,None)))
        b["tag"]=tagged(s,t,b)
        c.execute("INSERT INTO history_batch(tenant,batch_id,state,row_count,raw_bytes,created,committed,cipher_sha,cipher_bytes,tag) VALUES(?,?,?,?,?,?,?,?,?,?)",
                  tuple(b[k] for k in META)+ (b["tag"],))
        for r in rows:
            require(c.execute("UPDATE history_outbox SET batch_id=? WHERE tenant=? AND event_no=? AND batch_id IS NULL",(b["batch_id"],t,r["event_no"])).rowcount==1,"CLAIM_RACE")
        return b,rows
def verify_locators(c,t,b,rows):
    actual=[tuple(r[k] for k in LOC) for r in c.all("SELECT event_no,asset,source,code,received FROM history_index WHERE tenant=? AND batch_id=? ORDER BY event_no",(t,b["batch_id"]))]
    require(actual==[tuple(r[k] for k in LOC) for r in rows],"INDEX_PROOF")
def drain(s,t,store,key,hook=lambda phase:None):
    require(t in TENANTS,"TENANT");validate_history_key(s.keys["audit"],key)
    claimed=claim(s,t,store,key)
    if claimed is None:return {"rows":0,"replay":False}
    b,rows=claimed;hook("claimed")
    raw=match(b,rows);candidate=encrypt_history(key,purpose(t,b["batch_id"]),zlib.compress(raw,6))
    blob=store.put_once(t,b["batch_id"],candidate)
    require(decoded(s,t,b,blob,key)==rows,"PUBLISH_PROOF")
    hook("published")
    with s.db.tx(True) as c:
        s.ready(c);c.tenant(t,True)
        from .custody_binding import enforce
        enforce(c,store);enforce_key(c,key)
        cur=checked(s,t,c.one("SELECT * FROM history_batch WHERE tenant=? AND batch_id=?",(t,b["batch_id"])))
        if cur["state"]=="committed":
            require(decoded(s,t,cur,blob,key)==rows,"REPLAY_PROOF")
            verify_locators(c,t,cur,rows)
            return {"rows":len(rows),"replay":True}
        require(cur==b and batch_rows(c,s,t,cur)==rows,"CLAIM_PROOF")
        for r in rows:
            c.execute("INSERT INTO history_index(tenant,event_no,asset,source,code,received,batch_id) VALUES(?,?,?,?,?,?,?)",(t,*(r[k] for k in LOC),b["batch_id"]))
        cur.update(state="committed",committed=s.now(),cipher_sha=sha(blob),cipher_bytes=len(blob))
        cur["tag"]=tagged(s,t,cur)
        require(c.execute("UPDATE history_batch SET state=?,committed=?,cipher_sha=?,cipher_bytes=?,tag=? WHERE tenant=? AND batch_id=? AND state='pending'",
                  (cur["state"],cur["committed"],cur["cipher_sha"],cur["cipher_bytes"],cur["tag"],t,b["batch_id"])).rowcount==1,"CONFIRM_RACE")
        require(c.execute("DELETE FROM history_outbox WHERE tenant=? AND batch_id=?",(t,b["batch_id"])).rowcount==len(rows),"CONFIRM_COUNT")
        s.audit(c,t,"system:history","history_batch_committed",b["batch_id"])
    hook("committed");return {"rows":len(rows),"replay":False}

def snapshot(c):
    if c.pg:c.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ READ ONLY")
def counts(c,t,p):
    n=c.one("SELECT count(*) n,min(received) oldest FROM history_outbox WHERE tenant=?",(t,))
    i=c.one("SELECT count(*) n FROM history_index WHERE tenant=?",(t,))["n"]
    b=c.one("SELECT count(*) n FROM history_batch WHERE tenant=? AND state='committed'",(t,))["n"]
    return {"pending":n["n"],"oldest_pending":n["oldest"],"indexed":i,"batches":b,
            "reconciled":p["captured"]==n["n"]+i,"capacity_hold":n["n"]>=OUTBOX_CAP or p["captured"]>=HISTORY_CAP}
def safe_call(fn):
    try:return fn()
    except (ValueError,TypeError,KeyError,OSError,InvalidTag,zlib.error,AgentError):deny(503,"history_integrity")

class History:
    def __init__(self,s,store=None,key=None):
        self.s=s;self.store=store;self.key=key;self.siem=Siem(s)
        if store is not None:validate_history_key(s.keys["audit"],key)
    def status(self,token):
        with self.s.db.tx() as c:
            snapshot(c);a=self.siem.actor(c,token);t=a["tenant"]
            installed=present(c);p=policy(c,t) if installed else None
            from .custody_binding import binding,matches
            mode=binding(c) if installed else "local"
            return {"available":installed and matches(c,self.store) and matches_key(c,self.key),"storage_mode":"dual-s3" if mode!="local" else "local","required_copies":2 if mode!="local" else 1,"active":p is not None,
                    "crypto_generation":(key_metadata(self.key) or {}).get("generation",0),
                    "policy":p,"outbox_cap":OUTBOX_CAP,"history_cap":HISTORY_CAP,
                    **(counts(c,t,p) if p else {})}
    def resilience(self,token):
        from .resilience import scan
        with self.s.db.tx() as c:
            snapshot(c);a=self.siem.actor(c,token);t=a["tenant"]
            from .custody_binding import matches,binding
            if not policy(c,t) or not matches(c,self.store) or not matches_key(c,self.key) or binding(c)=="local":
                deny(409,"history_unavailable")
            result=safe_call(lambda:scan(c,self.s,t,self.store,self.key))
            return {k:v for k,v in result.items() if k not in ("tenant","binding","records")}
    def configure(self,token,revision,hot_seconds,hot_limit):
        if not integer(revision,0,2_000_000_000) or not integer(hot_seconds,900,86400) or not integer(hot_limit,128,2000):
            deny(422,"invalid_request")
        s=self.s
        with s.db.tx(True) as c:
            a=self.siem.actor(c,token,True);t=a["tenant"]
            from .custody_binding import matches
            if not present(c) or not matches(c,self.store) or not matches_key(c,self.key):deny(409,"history_unavailable")
            p=policy(c,t)
            if revision!=(p["revision"] if p else 0):deny(409,"history_revision")
            if not p:
                if any(c.one(sql,(t,)) for sql in (
                    "SELECT 1 FROM siem_stream WHERE tenant=? AND mode<>'synthetic' LIMIT 1",
                    "SELECT 1 FROM siem_events WHERE tenant=? AND mode<>'synthetic' LIMIT 1")):deny(409,"history_mode")
                st=stats(c,t)
                c.execute("INSERT INTO history_policy(tenant,revision,hot_seconds,hot_limit,activation_cursor,prior_pruned,captured) VALUES(?,1,?,?,?,?,0)",
                          (t,hot_seconds,hot_limit,st["event_cursor"],st["pruned"]))
            else:
                c.execute("UPDATE history_policy SET revision=revision+1,hot_seconds=?,hot_limit=? WHERE tenant=?",(hot_seconds,hot_limit,t))
            s.audit(c,t,a["uid"],"history_policy_changed",str(revision+1))
            return policy(c,t)
    def search(self,token,source="",code="",asset="",before=2**53-1,limit=25,received_from=0,received_to=4102444800):
        if (source and source not in SOURCES or code and code not in CATALOG or asset and not ident(asset)
            or not integer(before,1,2**53-1) or not integer(limit,1,50)
            or not integer(received_from,0,4102444800) or not integer(received_to,received_from,4102444800)):deny(422,"invalid_request")
        s=self.s
        with s.db.tx() as c:
            snapshot(c);a=self.siem.actor(c,token);t=a["tenant"]
            p=policy(c,t)
            from .custody_binding import matches
            if not p or not matches(c,self.store) or not matches_key(c,self.key):deny(409,"history_unavailable")
            if not counts(c,t,p)["reconciled"]:deny(503,"history_integrity")
            locs=c.all("""SELECT * FROM (
                SELECT event_no,asset,source,code,received,batch_id,'pending' AS tier FROM history_outbox WHERE tenant=?
                UNION ALL SELECT event_no,asset,source,code,received,batch_id,'archived' AS tier FROM history_index WHERE tenant=?
                UNION ALL SELECT event_no,asset,source,code,received,NULL AS batch_id,'hot' AS tier FROM siem_events WHERE tenant=?
                ) h WHERE (?='' OR source=?) AND (?='' OR code=?) AND (?='' OR asset=?)
                AND event_no<? AND received>=? AND received<=? ORDER BY event_no DESC LIMIT ?""",
                (t,t,t,source,source,code,code,asset,asset,before,received_from,received_to,limit+1))
            def read():
                cache={};items=[]
                for loc in locs[:limit]:
                    if loc["tier"]=="hot":
                        r=c.one("SELECT * FROM siem_events WHERE tenant=? AND event_no=?",(t,loc["event_no"]))
                        require(r is not None,"HOT_MISSING")
                        row=row_check(s,t,{k:r[k] for k in FIELDS})
                    elif loc["tier"]=="pending":
                        r=c.one("SELECT * FROM history_outbox WHERE tenant=? AND event_no=?",(t,loc["event_no"]))
                        require(r is not None,"OUTBOX_MISSING")
                        row=row_check(s,t,{k:r[k] for k in FIELDS})
                    else:
                        bid=loc["batch_id"]
                        if bid not in cache:
                            b=checked(s,t,c.one("SELECT * FROM history_batch WHERE tenant=? AND batch_id=?",(t,bid)))
                            require(b["state"]=="committed","INDEX_STATE")
                            rows=decoded(s,t,b,self.store.get(t,bid),self.key);verify_locators(c,t,b,rows)
                            cache[bid]={r["event_no"]:r for r in rows}
                        row=cache[bid].get(loc["event_no"])
                    require(row is not None and all(row[k]==loc[k] for k in LOC),"LOCATOR_PROOF")
                    items.append({**{k:v for k,v in row.items() if k not in ("tag","tenant")},"tier":loc["tier"],"integrity":"verified_local"})
                return {"events":items,"next_before":items[-1]["event_no"] if len(locs)>limit else None,"scope":"hot_and_history_since_activation"}
            return safe_call(read)

def scrub(s,t,store,key):
    require(t in TENANTS,"TENANT");validate_history_key(s.keys["audit"],key)
    with s.db.tx() as c:
        snapshot(c);s.ready(c);c.tenant(t);p=policy(c,t)
        if not p:return {"active":False}
        from .custody_binding import enforce
        enforce(c,store);enforce_key(c,key)
        if hasattr(store,"strict_view"):store=store.strict_view()
        summary=counts(c,t,p);require(summary["reconciled"],"COUNTER_PROOF")
        total=0
        for r in c.all("SELECT * FROM history_batch WHERE tenant=? ORDER BY batch_id",(t,)):
            b=checked(s,t,r)
            if b["state"]=="pending":batch_rows(c,s,t,b);continue
            rows=decoded(s,t,b,store.get(t,b["batch_id"]),key)
            verify_locators(c,t,b,rows);total+=len(rows)
        require(total==summary["indexed"],"INDEX_COUNT")
        for r in c.all("SELECT * FROM history_outbox WHERE tenant=?",(t,)):
            row_check(s,t,{k:r[k] for k in FIELDS})
        return {"active":True,**summary,"verified_archived":total,"verified_pending":summary["pending"]}
