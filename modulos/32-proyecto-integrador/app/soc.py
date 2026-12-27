"""SOC de aula: casos por activo/regla, señales, revisión CAS y timeline acotada."""
import json
import hmac
from .crypto import canonical,sha,mac
from .service import deny,new_id
from .mfa import require_identity_mfa
from .soc_rules import Rules,RULES,SEVERITY,evaluate

CASE_LIMIT=200
EVENT_LIMIT=48
ACTIONS=("capacity_review","service_health_review","certificate_review","configuration_review",
         "connectivity_review","evidence_review","validate_retest")
OUTCOMES=("planned","completed","blocked")
NEXT={"open":"acknowledged","acknowledged":"investigating","investigating":"resolved"}
NOTICES=("opened","escalated","signal_changed","assigned")

def dump(x): return canonical(x).decode("utf-8")
def tag(s,t,iid,domain,value):
    return mac(bytes.fromhex(s.keys["audit"]),["lab32-soc-v1",t,iid,domain,value])

def validate_evidence(s,t,row):
    for kind in ("first","last"):
        try:
            value=json.loads(row[kind+"_evidence"])
            valid=hmac.compare_digest(row[kind+"_tag"],tag(s,t,row["id"],kind,value))
        except (ValueError,TypeError): valid=False
        if not valid: deny(503,"soc_integrity")

def checked_events(s,c,t,iid,event_index):
    rows=c.all("SELECT event_no,stamp,actor,kind,details,tag FROM soc_events WHERE tenant=? AND incident=? ORDER BY event_no DESC LIMIT 48",(t,iid))
    expected=list(range(event_index,max(0,event_index-EVENT_LIMIT),-1))
    if [r["event_no"] for r in rows]!=expected: deny(503,"soc_integrity")
    events=[]
    for r in rows:
        try:
            details=json.loads(r["details"])
            valid=hmac.compare_digest(r["tag"],tag(s,t,iid,"event",[r["event_no"],r["stamp"],r["actor"],r["kind"],details]))
        except (ValueError,TypeError):valid=False
        if not valid: deny(503,"soc_integrity")
        item=dict(r);item.pop("tag");item["details"]=details;events.append(item)
    return events

def rules(c,t):
    r=c.one("SELECT revision,config FROM soc_policy WHERE tenant=?",(t,))
    return (Rules.model_validate_json(r["config"]),r["revision"]) if r else (Rules(),0)

def snapshot(c,t,aid):
    a=c.one("SELECT id,label,enabled,sample_index FROM assets WHERE tenant=? AND id=?",(t,aid))
    if not a: deny(404,"not_found")
    cred=c.one("SELECT last_seq,last_received,generation FROM agent_credentials WHERE tenant=? AND asset=?",(t,aid))
    rec=None
    if cred and cred["last_seq"]>0:
        rec=c.one("SELECT sample_no,received,payload FROM agent_samples WHERE tenant=? AND asset=? AND sample_no=? AND generation=?",
                  (t,aid,a["sample_index"],cred["generation"]))
    return {"id":aid,"label":a["label"],"enabled":bool(a["enabled"]),"sample_no":rec["sample_no"] if rec else 0,
            "received":rec["received"] if rec else 0,"payload":json.loads(rec["payload"]) if rec else None}

def event(s,c,t,iid,actor,kind,details):
    row=c.one("SELECT event_index FROM soc_incidents WHERE tenant=? AND id=?",(t,iid))
    checked_events(s,c,t,iid,row["event_index"])
    n=row["event_index"]+1
    stamp=s.now();proof=tag(s,t,iid,"event",[n,stamp,actor,kind,details])
    c.execute("INSERT INTO soc_events VALUES(?,?,?,?,?,?,?,?)",(t,iid,n,stamp,actor,kind,dump(details),proof))
    c.execute("UPDATE soc_incidents SET event_index=? WHERE tenant=? AND id=?",(n,t,iid))
    c.execute("DELETE FROM soc_events WHERE tenant=? AND incident=? AND event_no<=?",(t,iid,n-EVENT_LIMIT))
    s.audit(c,t,actor,"soc_"+kind,iid)

def reconcile_asset(s,c,t,aid,policy=None):
    """Se llama dentro de la transacción y lock de tenant del heartbeat o sweep."""
    config,rev=policy or rules(c,t)
    a=snapshot(c,t,aid);now=s.now()
    return reconcile_signals(s,c,t,aid,evaluate(config,rev,a,now))

def reconcile_signals(s,c,t,aid,signals):
    now=s.now()
    out={"opened":0,"changed":0,"untracked":0}
    active={r["rule"]:r for r in c.all("SELECT * FROM soc_incidents WHERE tenant=? AND asset=? AND workflow<>'resolved'",(t,aid))}
    for code,e in signals.items():
        x=active.get(code);signal=e["signal"];sev=e["severity"]; sample=e["sample_no"]
        if x is None:
            if signal!="present": continue
            if c.one("SELECT count(*) n FROM soc_incidents WHERE tenant=?",(t,))["n"]>=CASE_LIMIT:
                c.execute("""INSERT INTO soc_overflow(tenant,n,last_seen) VALUES(?,1,?)
                  ON CONFLICT(tenant) DO UPDATE SET n=soc_overflow.n+1,last_seen=excluded.last_seen""",(t,now))
                out["untracked"]+=1;continue
            iid=new_id();evidence=dump(e)
            c.execute("""INSERT INTO soc_incidents(
                tenant,id,asset,rule,workflow,signal,severity,peak,owner,revision,opened_at,updated_at,last_seen,last_sample,occurrences,event_index,first_evidence,last_evidence,first_tag,last_tag,resolved_at,resolution)
                VALUES(?,?,?,?,'open','present',?,?,NULL,1,?,?,?,?,1,0,?,?,?,?,NULL,NULL)""",
                (t,iid,aid,code,sev,sev,now,now,now,sample,evidence,evidence,tag(s,t,iid,"first",e),tag(s,t,iid,"last",e)))
            event(s,c,t,iid,"system:soc","opened",e);out["opened"]+=1
            continue
        validate_evidence(s,t,x)
        prior=x["signal"];severity=sev if signal=="present" else x["severity"]
        peak=max((x["peak"],severity),key=SEVERITY.get)
        sign_changed=signal!=prior or severity!=x["severity"]
        new_obs=sample>x["last_sample"]
        # Un sweep repetido no cuenta otra observación; stale cuenta al cambiar a present.
        count=int(signal=="present" and (sign_changed and prior!="present" or new_obs))
        old_e=json.loads(x["last_evidence"])
        window_changed=e.get("source")=="siem" and any(e.get(k)!=old_e.get(k) for k in ("value","coverage","event_refs","mode"))
        if not sign_changed and not new_obs and not window_changed and e["policy_revision"]==old_e["policy_revision"]: continue
        c.execute("""UPDATE soc_incidents SET signal=?,severity=?,peak=?,last_seen=?,last_sample=?,occurrences=occurrences+?,
          last_evidence=?,last_tag=?,revision=revision+?,updated_at=? WHERE tenant=? AND id=?""",
          (signal,severity,peak,now if count else x["last_seen"],max(sample,x["last_sample"]),count,dump(e),tag(s,t,x["id"],"last",e),int(sign_changed),
           now if sign_changed else x["updated_at"],t,x["id"]))
        if sign_changed:
            kind="escalated" if signal=="present" and SEVERITY[severity]>SEVERITY[x["severity"]] else "signal_changed"
            event(s,c,t,x["id"],"system:soc",kind,e);out["changed"]+=1
    return out

def sweep_tenant(s,c,t):
    config=rules(c,t)
    total={"opened":0,"changed":0,"untracked":0,"assets":0}
    for a in c.all("SELECT id FROM assets WHERE tenant=? ORDER BY id LIMIT 40",(t,)):
        result=reconcile_asset(s,c,t,a["id"],config)
        for k,v in result.items():total[k]+=v
        total["assets"]+=1
    return total

def public_case(row,detail=False):
    x=dict(row)
    last_raw=x.pop("last_evidence");first_raw=x.pop("first_evidence")
    x.pop("tenant",None)
    x.pop("first_tag",None);x.pop("last_tag",None)
    if detail:
        e=json.loads(last_raw);first=json.loads(first_raw)
        x.update(last_evidence=e,first_evidence=first,last_evidence_sha256=sha(canonical(e)),first_evidence_sha256=sha(canonical(first)))
    return x

class Soc:
    def __init__(self,s): self.s=s
    def actor(self,c,token,write=False,manager=False):
        a=self.s.actor(c,token,write)
        if a["role"] not in ("manager","editor") or manager and a["role"]!="manager": deny(403,"forbidden")
        if write and a["role"]=="manager": require_identity_mfa(self.s,c,a)
        return a
    def case(self,c,a,iid):
        row=c.one("""SELECT i.*,a.label AS asset_label,u.login AS owner_login
             FROM soc_incidents i JOIN assets a ON a.tenant=i.tenant AND a.id=i.asset
             LEFT JOIN users u ON u.tenant=i.tenant AND u.id=i.owner
             WHERE i.tenant=? AND i.id=? AND (?='manager' OR i.owner=?)""",(a["tenant"],iid,a["role"],a["uid"]))
        if not row: deny(404,"not_found")
        validate_evidence(self.s,a["tenant"],row)
        return row
    def overview(self,token):
        with self.s.db.tx() as c:
            a=self.actor(c,token);t=a["tenant"];scope=(t,a["role"],a["uid"])
            rows=c.all("""SELECT i.*,a.label AS asset_label,u.login AS owner_login
              FROM soc_incidents i JOIN assets a ON a.tenant=i.tenant AND a.id=i.asset
              LEFT JOIN users u ON u.tenant=i.tenant AND u.id=i.owner
              WHERE i.tenant=? AND (?='manager' OR i.owner=?)
              ORDER BY CASE WHEN i.workflow='resolved' THEN 1 ELSE 0 END,
                CASE i.peak WHEN 'critical' THEN 0 WHEN 'warning' THEN 1 ELSE 2 END,i.updated_at DESC,i.id LIMIT 200""",scope)
            notices=c.all("""SELECT e.incident,e.event_no,e.stamp,e.kind,i.rule,a.label AS asset_label
              FROM soc_events e JOIN soc_incidents i ON i.tenant=e.tenant AND i.id=e.incident
              JOIN assets a ON a.tenant=i.tenant AND a.id=i.asset
              WHERE e.tenant=? AND (?='manager' OR i.owner=?)
                AND e.kind IN ('opened','escalated','signal_changed','assigned')
              ORDER BY e.stamp DESC,e.incident,e.event_no DESC LIMIT 20""",scope)
            result={"cases":[public_case(x) for x in rows],"notifications":[dict(x) for x in notices],
                    "case_limit":CASE_LIMIT,"event_limit":EVENT_LIMIT,"role":a["role"],"now":self.s.now()}
            if a["role"]=="manager":
                config,rev=rules(c,t)
                over=c.one("SELECT n,last_seen FROM soc_overflow WHERE tenant=?",(t,))
                result.update(rules=config.model_dump(),rules_revision=rev,overflow=dict(over) if over else {"n":0,"last_seen":None},
                    assignees=[dict(x) for x in c.all("SELECT id,login,role FROM users WHERE tenant=? AND enabled=1 AND role IN ('editor','manager') ORDER BY login LIMIT 60",(t,))])
            return result
    def detail(self,token,iid):
        with self.s.db.tx() as c:
            a=self.actor(c,token);x=self.case(c,a,iid)
            events=checked_events(self.s,c,a["tenant"],iid,x["event_index"])
            return {"case":public_case(x,True),"events":events,"integrity":"verified_local"}
    def update_rules(self,token,expected,config):
        with self.s.db.tx(True) as c:
            a=self.actor(c,token,True,True);t=a["tenant"];_,rev=rules(c,t)
            if expected!=rev: deny(409,"soc_stale")
            c.execute("""INSERT INTO soc_policy VALUES(?,?,?) ON CONFLICT(tenant)
                       DO UPDATE SET revision=excluded.revision,config=excluded.config""",(t,rev+1,dump(config.model_dump())))
            self.s.audit(c,t,a["uid"],"soc_rules_updated","rules")
            # Policy evaluation uses current snapshots, count only new matching samples or phase changes.
            return {"revision":rev+1,"sweep":sweep_tenant(self.s,c,t)}
    def sweep(self,token):
        with self.s.db.tx(True) as c:
            a=self.actor(c,token,True,True)
            return sweep_tenant(self.s,c,a["tenant"])
    def change(self,token,iid,expected,operation,**args):
        s=self.s
        with s.db.tx(True) as c:
            a=self.actor(c,token,True,operation=="assign");t=a["tenant"];x=self.case(c,a,iid)
            if x["revision"]!=expected: deny(409,"soc_stale")
            if x["workflow"]=="resolved": deny(409,"soc_closed")
            now=s.now()
            if operation=="assign":
                uid=args["owner"]
                if uid is not None:
                    r=c.one("SELECT id FROM users WHERE tenant=? AND id=? AND enabled=1 AND role IN ('editor','manager')",(t,uid))
                    if not r: deny(404,"not_found")
                if uid==x["owner"]: return {"revision":expected,"changed":False}
                c.execute("UPDATE soc_incidents SET owner=? WHERE tenant=? AND id=?",(uid,t,iid))
                kind="assigned";details={"owner":uid}
            elif operation=="transition":
                state=args["workflow"]
                if NEXT.get(x["workflow"])!=state: deny(409,"soc_transition")
                resolution=None
                if state=="resolved":
                    # Check live snapshot, not solely the last cached incident state.
                    from .siem_model import SIEM_RULES
                    if x["rule"] in SIEM_RULES:
                        from .siem import signals
                        e=signals(s,c,t,x["asset"],now)[x["rule"]]
                    else:
                        config,rev=rules(c,t);e=evaluate(config,rev,snapshot(c,t,x["asset"]),now)[x["rule"]]
                    if e.get("source")=="siem" and e["signal"]=="clear" and json.loads(x["first_evidence"]).get("mode")!=e.get("mode"): deny(409,"soc_unverified")
                    if x["signal"] not in ("clear","inactive") or e["signal"]!=x["signal"]: deny(409,"soc_unverified")
                    if not args["confirm"]: deny(422,"explicit_confirmation_required")
                    resolution="recovered" if e["signal"]=="clear" else "retired"
                c.execute("UPDATE soc_incidents SET workflow=?,resolved_at=?,resolution=? WHERE tenant=? AND id=?",
                    (state,now if resolution else None,resolution,t,iid))
                kind="transition";details={"from":x["workflow"],"to":state,"resolution":resolution}
            elif operation=="action":
                if args["action"] not in ACTIONS or args["outcome"] not in OUTCOMES: deny(422,"invalid_request")
                kind="action";details={"action":args["action"],"outcome":args["outcome"]}
            else: deny(422,"invalid_request")
            cur=c.execute("UPDATE soc_incidents SET revision=revision+1,updated_at=? WHERE tenant=? AND id=? AND revision=?",(now,t,iid,expected))
            if cur.rowcount!=1: deny(409,"soc_stale")
            event(s,c,t,iid,a["uid"],kind,details)
            return {"revision":expected+1,"changed":True}
