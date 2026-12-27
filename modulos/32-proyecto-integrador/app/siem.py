"""SIEM de aula: cola transaccional, índice autenticado, ventanas temporales y búsqueda acotada."""
import hmac
import json
from .crypto import canonical,sha,mac
from .service import deny
from .assets import AGENT_PATTERN,digest
from .mfa import require_identity_mfa
from .siem_model import Batch,BatchV2,parse_batch,normalize,correlate,CATALOG,SOURCES,SIEM_RULES,WINDOW_MAX,PERIOD,CLOCK_SKEW,LOCAL_MAX_AGE,LOCAL_FUTURE

QUEUE_LIMIT=128
EVENT_LIMIT=2000
RETENTION=86400
TICK_BATCHES=8
CHECKPOINT_FRESH=120
EVENT_COLUMNS=("event_no","asset","generation","batch_seq","offset_no","source","code","category","severity","count","observed","received","processed")

def dump(value):return canonical(value).decode("utf-8")
def proof(s,t,domain,value):return mac(bytes.fromhex(s.keys["audit"]),["lab32-siem-v1",t,domain,value])
def stats(c,t):
    row=c.one("SELECT event_cursor,processed_batches,processed_events,pruned,last_tick,gap_until FROM siem_stats WHERE tenant=?",(t,))
    return dict(row) if row else {"event_cursor":0,"processed_batches":0,"processed_events":0,"pruned":0,"last_tick":None,"gap_until":0}
def ensure_stats(c,t):
    c.execute("INSERT INTO siem_stats(tenant) VALUES(?) ON CONFLICT(tenant) DO NOTHING",(t,))
def event_material(row):
    # v6 synthetic tags remain valid; local provenance is part of a distinct MAC domain.
    fields=[row[k] for k in EVENT_COLUMNS]
    return fields if row["mode"]=="synthetic" else fields+["local_vm"]
def validated_event(s,t,row):
    x={k:row[k] for k in EVENT_COLUMNS};x["mode"]=row["mode"]
    try:valid=hmac.compare_digest(row["tag"],proof(s,t,"event",event_material(x)))
    except (ValueError,TypeError):valid=False
    if not valid:deny(503,"siem_integrity")
    return x
def batch_material(row,payload):
    return [row[k] for k in ("asset","generation","sequence","received")]+[payload]

def prune(c,t,now):
    """Poda por edad y por cuota; si corta la ventana, marca cobertura degradada."""
    from .history_schema import hot_limits
    retention,event_limit=hot_limits(c,t,(RETENTION,EVENT_LIMIT))
    cutoff=now-retention
    old=c.execute("DELETE FROM siem_events WHERE tenant=? AND received<?",(t,cutoff)).rowcount
    n=c.one("SELECT count(*) n FROM siem_events WHERE tenant=?",(t,))["n"]
    capped=0;gap=stats(c,t)["gap_until"]
    if n>event_limit:
        keep=c.one("SELECT event_no FROM siem_events WHERE tenant=? ORDER BY event_no DESC LIMIT 1 OFFSET ?",(t,event_limit-1))["event_no"]
        last=c.one("SELECT max(received) m FROM siem_events WHERE tenant=? AND event_no<?",(t,keep))["m"]
        capped=c.execute("DELETE FROM siem_events WHERE tenant=? AND event_no<?",(t,keep)).rowcount
        if last is not None:gap=max(gap,last+WINDOW_MAX)
    c.execute("UPDATE siem_stats SET pruned=pruned+?,gap_until=? WHERE tenant=?",(old+capped,gap,t))
    return old+capped

def signals(s,c,t,aid,now=None):
    now=s.now() if now is None else now
    asset=c.one("SELECT enabled FROM assets WHERE tenant=? AND id=?",(t,aid))
    if not asset:deny(404,"not_found")
    cred=c.one("SELECT generation FROM agent_credentials WHERE tenant=? AND asset=?",(t,aid))
    if not asset["enabled"]:return correlate([],now,False,False)
    if not cred:return correlate([],now,False)
    generation=cred["generation"]
    stream=c.one("SELECT mode FROM siem_stream WHERE tenant=? AND asset=? AND generation=?",(t,aid,generation))
    mode=stream["mode"] if stream else "synthetic"
    rows=c.all("""SELECT * FROM siem_events WHERE tenant=? AND asset=? AND generation=? AND received>=? AND received<=?
        ORDER BY event_no LIMIT 2000""",(t,aid,generation,now-WINDOW_MAX,now))
    events=[validated_event(s,t,r) for r in rows]
    if any(r['mode']!=mode for r in events):deny(503,'siem_integrity')
    pending=c.one("SELECT count(*) n FROM siem_queue WHERE tenant=? AND asset=? AND generation=?",(t,aid,generation))["n"]
    checkpoint=max((r["received"] for r in events if r["code"]=="collector_checkpoint"),default=None)
    cover=checkpoint is not None and 0<=now-checkpoint<=CHECKPOINT_FRESH and not pending and now>stats(c,t)["gap_until"]
    return correlate(events,now,cover,mode=mode)
def reconcile(s,c,t,aid):
    from .soc import reconcile_signals
    return reconcile_signals(s,c,t,aid,signals(s,c,t,aid))

def tick_tenant(s,c,t):
    """Una invocación acotada bajo lock de tenant; el ACK de ingestión no implica indexado."""
    now=s.now();ensure_stats(c,t)
    rows=c.all("""SELECT * FROM siem_queue WHERE tenant=? AND state='pending'
        ORDER BY received,asset,generation,sequence LIMIT 8""",(t,))
    st=stats(c,t);cursor=st["event_cursor"]
    processed=0;events=0;held=0
    for row in rows:
        params=(t,row["asset"],row["generation"],row["sequence"])
        try:
            payload=json.loads(row["payload"])
            good=hmac.compare_digest(row["tag"],proof(s,t,"batch",batch_material(row,payload)))
            body=parse_batch(payload)
            if not good or body.sequence!=row["sequence"]:raise ValueError("batch proof")
        except (ValueError,TypeError):
            c.execute("UPDATE siem_queue SET state='held',reason='integrity' WHERE tenant=? AND asset=? AND generation=? AND sequence=?",params)
            s.audit(c,t,"system:siem","siem_batch_held",row["asset"]);held+=1;continue
        for offset,wire in enumerate(body.events,1):
            cursor+=1;item={"event_no":cursor,"asset":row["asset"],"generation":row["generation"],"batch_seq":row["sequence"],"offset_no":offset,
                **normalize(wire),"received":row["received"],"processed":now,"mode":body.mode}
            c.execute("""INSERT INTO siem_events(tenant,event_no,asset,generation,batch_seq,offset_no,source,code,category,severity,count,observed,received,processed,tag,mode)
                VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (t,*(item[k] for k in EVENT_COLUMNS),proof(s,t,"event",event_material(item)),body.mode))
            events+=1
        if isinstance(body,BatchV2):
            from .siem_health import save_report
            save_report(s,c,t,row,body)
        c.execute("DELETE FROM siem_queue WHERE tenant=? AND asset=? AND generation=? AND sequence=?",params)
        processed+=1
    c.execute("UPDATE siem_stats SET event_cursor=?,processed_batches=processed_batches+?,processed_events=processed_events+?,last_tick=? WHERE tenant=?",(cursor,processed,events,now,t))
    removed=prune(c,t,now)
    result={"batches":processed,"events":events,"held":held,"pruned":removed,"opened":0,"changed":0,"untracked":0}
    for a in c.all("SELECT id FROM assets WHERE tenant=? ORDER BY id LIMIT 40",(t,)):
        for k,v in reconcile(s,c,t,a["id"]).items():result[k]+=v
    return result

class Siem:
    def __init__(self,s):self.s=s
    def actor(self,c,token,write=False):
        a=self.s.actor(c,token,write)
        if a["role"]!="manager":deny(403,"forbidden")
        if write:require_identity_mfa(self.s,c,a)
        return a
    def ingest(self,raw,body):
        s=self.s
        if not isinstance(raw,str) or not AGENT_PATTERN.fullmatch(raw):deny(401,"invalid_agent")
        hashed=digest(s.keys,raw);payload=body.model_dump(mode="json");body_hash=sha(canonical(payload))
        with s.db.tx(True) as c:
            s.ready(c)
            row=c.one("SELECT tenant,asset FROM agent_credentials WHERE token_hash=?",(hashed,))
            if not row:deny(401,"invalid_agent")
            t=row["tenant"];aid=row["asset"];c.tenant(t,True)
            cred=c.one("SELECT generation FROM agent_credentials WHERE token_hash=? AND tenant=? AND asset=?",(hashed,t,aid))
            enabled=c.one("SELECT enabled FROM assets WHERE tenant=? AND id=?",(t,aid))
            if not cred or not enabled or not enabled["enabled"]:deny(401,"invalid_agent")
            generation=cred["generation"];now=s.now();seq=body.sequence
            if body.mode!="synthetic":
                from .history_schema import policy
                if policy(c,t):deny(409,"history_mode")
            prior=c.one("SELECT generation,last_seq,last_digest,last_received,mode FROM siem_stream WHERE tenant=? AND asset=?",(t,aid))
            same=prior and prior["generation"]==generation
            latest=prior["last_seq"] if same else 0
            if same and seq==latest and hmac.compare_digest(body_hash,prior["last_digest"]):
                return {"sequence":seq,"duplicate":True,"received":prior["last_received"]}
            if prior and body.mode!=prior["mode"]:deny(409,"siem_mode")
            if seq!=latest+1:deny(409,"siem_sequence")
            if body.mode=="synthetic":
                bad_clock=any(abs(now-e.observed_at)>CLOCK_SKEW for e in body.events)
            else:
                bad_clock=any(not -LOCAL_FUTURE<=now-e.observed_at<=LOCAL_MAX_AGE for e in body.events)
            if bad_clock:deny(422,"siem_clock")
            if same and now-prior["last_received"]<PERIOD:deny(429,"siem_rate")
            if c.one("SELECT count(*) n FROM siem_queue WHERE tenant=?",(t,))["n"]>=QUEUE_LIMIT:deny(429,"siem_queue_full")
            q={"asset":aid,"generation":generation,"sequence":seq,"received":now}
            c.execute("INSERT INTO siem_queue VALUES(?,?,?,?,?,?,?,'pending',NULL)",(t,aid,generation,seq,now,dump(payload),proof(s,t,"batch",batch_material(q,payload))))
            c.execute("""INSERT INTO siem_stream(tenant,asset,generation,last_seq,last_digest,last_received,mode) VALUES(?,?,?,?,?,?,?) ON CONFLICT(tenant,asset)
                DO UPDATE SET generation=excluded.generation,last_seq=excluded.last_seq,last_digest=excluded.last_digest,last_received=excluded.last_received,mode=excluded.mode""",
                (t,aid,generation,seq,body_hash,now,body.mode))
            if seq==1:s.audit(c,t,"agent:"+aid,"siem_first_batch",aid)
            return {"sequence":seq,"duplicate":False,"received":now}
    def tick(self,token):
        with self.s.db.tx(True) as c:
            a=self.actor(c,token,True);return tick_tenant(self.s,c,a["tenant"])
    def overview(self,token):
        s=self.s
        with s.db.tx() as c:
            a=self.actor(c,token);t=a["tenant"];now=s.now()
            from .history_schema import hot_limits
            retention,event_limit=hot_limits(c,t,(RETENTION,EVENT_LIMIT))
            st=stats(c,t);q=c.all("SELECT state,count(*) n,min(received) oldest FROM siem_queue WHERE tenant=? GROUP BY state",(t,))
            count=c.one("SELECT count(*) n FROM siem_events WHERE tenant=? AND received>=?",(t,now-retention))["n"]
            sources=c.all("SELECT source,mode,count(*) n FROM siem_events WHERE tenant=? AND received>=? GROUP BY source,mode ORDER BY mode,source",(t,now-retention))
            pipeline=c.one("""SELECT count(*) n, sum(CASE WHEN processed-received>300 THEN 1 ELSE 0 END) late,
                max(processed-received) max_lag, avg(processed-received) mean_lag
                FROM siem_events WHERE tenant=? AND received>=? AND processed>=received""",(t,now-retention))
            lag={"n":pipeline["n"],"late":pipeline["late"] or 0,
                 "max_seconds":pipeline["max_lag"],"mean_seconds":round(float(pipeline["mean_lag"]),1) if pipeline["mean_lag"] is not None else None}
            from .soc import validate_evidence,checked_events
            cases=c.all("SELECT * FROM soc_incidents WHERE tenant=? AND rule IN ('siem_auth_burst','siem_http_errors','siem_multi_source_auth','siem_change_service')",(t,))
            delays={"receipt_to_case":[],"ack":[],"resolution":[]}
            for case in cases:
                validate_evidence(s,t,case);first=json.loads(case["first_evidence"])
                if first.get("received") is not None and case["opened_at"]>=first["received"]:delays["receipt_to_case"].append(case["opened_at"]-first["received"])
                for e in checked_events(s,c,t,case["id"],case["event_index"]):
                    if e["kind"]=="transition" and e["details"]["to"]=="acknowledged" and e["stamp"]>=case["opened_at"]:
                        delays["ack"].append(e["stamp"]-case["opened_at"]);break
                if case["resolved_at"] is not None and case["resolved_at"]>=case["opened_at"]:
                    delays["resolution"].append(case["resolved_at"]-case["opened_at"])
            metrics={k:{"mean_seconds":round(sum(v)/len(v),1) if v else None,"n":len(v)} for k,v in delays.items()}
            from .siem_health import worker_health,collector_health
            return {"worker":worker_health(c,t,now),"collectors":collector_health(s,c,t,now),"stats":st,"queue":{r["state"]:{"n":r["n"],"oldest":r["oldest"]} for r in q},"retained":count,
                "queue_preview":[dict(r) for r in c.all("""SELECT q.sequence,q.received,q.state,q.reason,a.label AS asset_label FROM siem_queue q
                   JOIN assets a ON a.tenant=q.tenant AND a.id=q.asset WHERE q.tenant=? ORDER BY q.received,q.asset,q.sequence LIMIT 20""",(t,))],
                "sources":[dict(r) for r in sources],"assets":[dict(r) for r in c.all("SELECT id,label FROM assets WHERE tenant=? ORDER BY label LIMIT 40",(t,))],
                "pipeline":lag,"metrics":metrics,"cases":len(cases),"case_open":sum(r["workflow"]!="resolved" for r in cases),
                "limits":{"queue":QUEUE_LIMIT,"events":event_limit,"retention_seconds":retention,"tick_batches":TICK_BATCHES},
                "catalog":[{"source":v[0],"code":k,"category":v[1],"severity":v[2]} for k,v in CATALOG.items()],"now":now}
    def search(self,token,source="",code="",asset="",hours=24,before=9007199254740991,limit=50,mode=""):
        s=self.s
        if source and source not in SOURCES or code and code not in CATALOG or mode not in ("","synthetic","local_vm"):deny(422,"invalid_request")
        with s.db.tx() as c:
            a=self.actor(c,token);t=a["tenant"];now=s.now()
            from .history_schema import hot_limits
            retention,_=hot_limits(c,t,(RETENTION,EVENT_LIMIT))
            rows=c.all("""SELECT e.*,a.label AS asset_label FROM siem_events e JOIN assets a ON e.tenant=a.tenant AND e.asset=a.id
              WHERE e.tenant=? AND (?='' OR e.source=?) AND (?='' OR e.code=?) AND (?='' OR e.asset=?)
              AND (?='' OR e.mode=?) AND e.received>=? AND e.event_no<? ORDER BY e.event_no DESC LIMIT ?""",
              (t,source,source,code,code,asset,asset,mode,mode,now-min(hours*3600,retention),before,limit+1))
            more=len(rows)>limit;items=[{**validated_event(s,t,r),"asset_label":r["asset_label"]} for r in rows[:limit]]
            return {"events":items,"next_before":items[-1]["event_no"] if more else None,"scope":mode or "all"}
    def detail(self,token,no):
        with self.s.db.tx() as c:
            a=self.actor(c,token);t=a["tenant"]
            from .history_schema import hot_limits
            retention,_=hot_limits(c,t,(RETENTION,EVENT_LIMIT))
            r=c.one("""SELECT e.*,a.label AS asset_label FROM siem_events e JOIN assets a ON e.tenant=a.tenant AND e.asset=a.id
                 WHERE e.tenant=? AND e.event_no=? AND e.received>=?""",(t,no,self.s.now()-retention))
            if not r:deny(404,"not_found")
            x=validated_event(self.s,t,r);return {"event":{**x,"asset_label":r["asset_label"]},"sha256":sha(canonical(x)),"integrity":"verified_local"}

def export_tenant(s,c,t):
    s.ready(c)
    if not c.one("SELECT id FROM tenants WHERE id=?",(t,)):deny(404,"not_found")
    now=s.now()
    from .history_schema import hot_limits
    retention,_=hot_limits(c,t,(RETENTION,EVENT_LIMIT))
    data={"schema_version":2,"tenant":t,"exported_at":now,"mode":"mixed","events":[validated_event(s,t,r) for r in c.all("SELECT * FROM siem_events WHERE tenant=? AND received>=? ORDER BY event_no LIMIT 2000",(t,now-retention))]}
    return {"archive":data,"tag":proof(s,t,"archive",data)}

def verify_archive(s,record):
    if not isinstance(record,dict) or set(record)!={"archive","tag"} or not isinstance(record["archive"],dict):return False
    data=record["archive"]
    if set(data)!={"schema_version","tenant","exported_at","mode","events"} or (data["schema_version"],data["mode"]) not in ((1,"synthetic"),(2,"mixed")) or not isinstance(data["tenant"],str) or not isinstance(data["events"],list) or len(data["events"])>EVENT_LIMIT or not isinstance(record["tag"],str):return False
    try:return hmac.compare_digest(record["tag"],proof(s,data["tenant"],"archive",data))
    except (ValueError,TypeError):return False
