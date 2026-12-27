"""Salud operativa por tenant y fuente; la declaración de un colector no acredita cobertura."""
import hmac
import json
from pydantic import TypeAdapter
from .siem_model import SourceReport
from .service import deny

FRESH=120
REPORTS=TypeAdapter(list[SourceReport])

def material(row,payload):
    return [row[k] for k in ("asset","generation","sequence","received","observed")]+[payload]

def save_report(s,c,t,row,body):
    """Sólo la generación activa puede renovar su reporte; mismo commit que índice."""
    from .siem import proof,dump
    cred=c.one("SELECT generation FROM agent_credentials WHERE tenant=? AND asset=?",(t,row["asset"]))
    if not cred or cred["generation"]!=row["generation"]:return
    payload=[r.model_dump(mode="json") for r in body.reports]
    observed=next(e.observed_at for e in body.events if e.code=="collector_checkpoint")
    item={**dict(row),"observed":observed}
    c.execute("""INSERT INTO siem_collector_report(tenant,asset,generation,sequence,received,observed,payload,tag)
       VALUES(?,?,?,?,?,?,?,?) ON CONFLICT(tenant,asset) DO UPDATE SET generation=excluded.generation,
       sequence=excluded.sequence,received=excluded.received,observed=excluded.observed,payload=excluded.payload,tag=excluded.tag
       WHERE siem_collector_report.generation<>excluded.generation OR siem_collector_report.sequence<excluded.sequence""",
       (t,row["asset"],row["generation"],row["sequence"],row["received"],observed,dump(payload),proof(s,t,"collector-report",material(item,payload))))

def verified(s,t,row):
    from .siem import proof
    try:
        payload=json.loads(row["payload"])
        good=hmac.compare_digest(row["tag"],proof(s,t,"collector-report",material(row,payload)))
        reports=REPORTS.validate_python(payload,strict=True)
        if not good or not 1<=len(reports)<=5 or len({r.source for r in reports})!=len(reports):raise ValueError()
    except (ValueError,TypeError):deny(503,"siem_integrity")
    return [r.model_dump(mode="json") for r in reports]

def collector_health(s,c,t,now):
    rows=c.all("""SELECT a.id,a.label,a.enabled,cr.generation AS active_generation,
       st.generation AS stream_generation,st.last_seq,st.last_received,st.mode
       FROM assets a LEFT JOIN agent_credentials cr ON cr.tenant=a.tenant AND cr.asset=a.id
       LEFT JOIN siem_stream st ON st.tenant=a.tenant AND st.asset=a.id
       WHERE a.tenant=? ORDER BY a.label,a.id LIMIT 40""",(t,))
    result=[]
    for r in rows:
        active=bool(r["enabled"] and r["active_generation"])
        current=active and r["active_generation"]==r["stream_generation"]
        last=r["last_received"] if current else None
        age=now-last if last is not None else None
        q=c.all("""SELECT state,count(*) n,min(received) oldest FROM siem_queue
           WHERE tenant=? AND asset=? AND generation=? GROUP BY state""",(t,r["id"],r["active_generation"] or ""))
        queue={x["state"]:x["n"] for x in q}
        report=c.one("SELECT * FROM siem_collector_report WHERE tenant=? AND asset=?",(t,r["id"]))
        sources=[];report_age=None;report_seq=None;observed_age=None;report_received_age=None
        if current and report and report["generation"]==r["active_generation"]:
            sources=verified(s,t,report)
            report_received_age=now-report["received"];observed_age=now-report["observed"]
            report_age=max(0,report_received_age,observed_age);report_seq=report["sequence"]
        if not r["enabled"]:state="inactive"
        elif not current:state="awaiting"
        elif age<0 or report_received_age is not None and report_received_age<0 or observed_age is not None and observed_age< -30:state="clock"
        elif age>FRESH:state="stale"
        elif queue.get("held",0):state="held"
        elif queue.get("pending",0):state="pending"
        elif r["mode"]=="synthetic":state="synthetic"
        elif not sources or report_seq!=r["last_seq"] or report_age>FRESH:state="unreported"
        elif any(x["state"]!="drained" or x["invalid"] for x in sources):state="degraded"
        else:state="declared_drained"
        result.append({"id":r["id"],"label":r["label"],"mode":r["mode"] if current else None,
            "state":state,"last_received":last,"age_seconds":age,"pending":queue.get("pending",0),"held":queue.get("held",0),
            "report_age_seconds":report_age,"report_observed_age_seconds":observed_age,"report_sequence":report_seq,"sources":sources,
            "coverage_certified":False})
    return result

def worker_health(c,t,now):
    row=c.one("SELECT * FROM siem_runtime WHERE tenant=?",(t,))
    if not row:return {"state":"not_started","next_due":None,"last_attempt":None,"last_success":None,
                       "failure_streak":0,"cycles":0,"failures":0,"last_error":None,"last_duration_ms":0}
    data=dict(row);data.pop("tenant")
    last=data["last_attempt"];success=data["last_success"]
    if last is None:state="not_started"
    elif last>now or success is not None and success>now:state="clock"
    elif now>data["next_due"]+30:state="stale"
    elif data["failure_streak"]:state="backoff"
    else:state="recent"
    return {**data,"state":state}
