"""Formato cerrado de eventos de aula. No acepta mensajes, usuarios, IP, rutas ni logs crudos."""
from typing import Literal
from pydantic import BaseModel,ConfigDict,Field,StrictInt,model_validator

Mode=Literal["synthetic","local_vm"]
Source=Literal["linux","nginx","postgres","application","docker","collector"]
Code=Literal["linux_auth_failure","linux_auth_success","linux_config_change",
             "nginx_http_4xx","nginx_http_5xx","postgres_auth_failure","postgres_connection_error",
             "application_auth_failure","application_auth_success","application_access_denied","application_error",
             "docker_service_stopped","docker_service_started","collector_checkpoint","collector_gap"]
CATALOG={
 "linux_auth_failure":("linux","authentication","warning"),
 "linux_auth_success":("linux","authentication","info"),
 "linux_config_change":("linux","change","info"),
 "nginx_http_4xx":("nginx","http","info"),
 "nginx_http_5xx":("nginx","availability","warning"),
 "postgres_auth_failure":("postgres","authentication","warning"),
 "postgres_connection_error":("postgres","availability","warning"),
 "application_auth_failure":("application","authentication","warning"),
 "application_auth_success":("application","authentication","info"),
 "application_access_denied":("application","authorization","warning"),
 "application_error":("application","availability","warning"),
 "docker_service_stopped":("docker","availability","warning"),
 "docker_service_started":("docker","availability","info"),
 "collector_checkpoint":("collector","coverage","info"),
 "collector_gap":("collector","coverage","warning"),
}
SOURCES=tuple(dict.fromkeys(v[0] for v in CATALOG.values()))
SIEM_RULES=("siem_auth_burst","siem_http_errors","siem_multi_source_auth","siem_change_service")
WINDOW_MAX=300
BATCH_MAX=16
PERIOD=5
CLOCK_SKEW=300
LOCAL_MAX_AGE=86400
LOCAL_FUTURE=30

class Closed(BaseModel):
    model_config=ConfigDict(extra="forbid",strict=True)
class WireEvent(Closed):
    source:Source
    code:Code
    observed_at:StrictInt=Field(ge=0,le=4_102_444_800)
    count:StrictInt=Field(ge=1,le=100)
    @model_validator(mode="after")
    def consistent(self):
        if CATALOG[self.code][0]!=self.source or self.code=="collector_checkpoint" and self.count!=1:
            raise ValueError("inconsistent event")
        return self
class Batch(Closed):
    schema_version:Literal[1]
    sequence:StrictInt=Field(ge=1,le=2_000_000_000)
    mode:Mode
    events:list[WireEvent]=Field(min_length=1,max_length=BATCH_MAX)
    @model_validator(mode="after")
    def checkpoint(self):
        if sum(x.code=="collector_checkpoint" for x in self.events)>1:
            raise ValueError("duplicate checkpoint")
        if self.mode=="local_vm" and any(x.count!=1 for x in self.events if x.code!="collector_gap"):
            raise ValueError("local observations must be individual")
        if self.mode=="synthetic" and any(x.code=="collector_gap" for x in self.events):
            raise ValueError("gap reserved for local collector")
        return self

ReportSource=Literal["linux","nginx","postgres","application","docker"]
ReportState=Literal["drained","backlog","partial","not_sampled"]
class SourceReport(Closed):
    source:ReportSource
    state:ReportState
    seen:StrictInt=Field(ge=0,le=128)
    ignored:StrictInt=Field(ge=0,le=128)
    invalid:StrictInt=Field(ge=0,le=128)
    remaining_bytes:StrictInt|None=Field(ge=0,le=2_000_000_000)
    rotations:StrictInt=Field(ge=0,le=1)
    @model_validator(mode="after")
    def valid(self):
        if self.ignored+self.invalid>self.seen:raise ValueError("report accounting")
        if self.state=="not_sampled":
            if self.seen or self.rotations or self.remaining_bytes is not None:raise ValueError("unsampled report")
        elif self.remaining_bytes is None or (self.state=="drained")!=(self.remaining_bytes==0):
            raise ValueError("remaining bytes inconsistent")
        return self

class BatchV2(Batch):
    schema_version:Literal[2]
    mode:Literal["local_vm"]
    reports:list[SourceReport]=Field(min_length=1,max_length=5)
    @model_validator(mode="after")
    def reports_match(self):
        if sum(x.code=="collector_checkpoint" for x in self.events)!=1:raise ValueError("checkpoint required")
        by={r.source:r for r in self.reports}
        if len(by)!=len(self.reports):raise ValueError("duplicate report source")
        for e in self.events:
            if e.source!="collector" and e.source not in by:raise ValueError("unreported event source")
        for r in self.reports:
            if sum(e.count for e in self.events if e.source==r.source)!=r.seen-r.ignored-r.invalid:
                raise ValueError("report accounting mismatch")
        invalid=sum(r.invalid for r in self.reports)
        gaps=[e.count for e in self.events if e.code=="collector_gap"]
        if gaps!=([min(100,invalid)] if invalid else []):raise ValueError("gap mismatch")
        return self

def parse_batch(payload):
    if isinstance(payload,dict) and payload.get("schema_version")==2:return BatchV2.model_validate(payload)
    return Batch.model_validate(payload)

def normalize(event):
    """Enriquecimiento determinista: la fuente y severidad no se confían al remitente."""
    src,category,severity=CATALOG[event.code]
    return {"source":src,"code":event.code,"category":category,"severity":severity,
            "observed":event.observed_at,"count":event.count}

def parse_fixture(line):
    """Formato sintético LAB32|unix|source|code|count; nunca un parser de logs reales."""
    if not isinstance(line,str) or len(line)>160 or not line.isascii(): raise ValueError("fixture inválido")
    fields=line.split("|")
    if len(fields)!=5 or fields[0]!="LAB32" or not fields[1].isdigit() or not fields[4].isdigit():
        raise ValueError("fixture inválido")
    return WireEvent(source=fields[2],code=fields[3],observed_at=int(fields[1]),count=int(fields[4]))

def scenario(sequence,now,name="normal"):
    scenarios={
      "normal":[("linux_auth_success",1),("application_auth_success",1),("collector_checkpoint",1)],
      "auth_burst":[("linux_auth_failure",4),("application_auth_failure",3),("postgres_auth_failure",2),("collector_checkpoint",1)],
      "http_errors":[("nginx_http_5xx",7),("application_error",2),("collector_checkpoint",1)],
      "change_service":[("linux_config_change",1),("docker_service_stopped",1),("collector_checkpoint",1)],
      "checkpoint":[("collector_checkpoint",1)],
    }
    if name not in scenarios:raise ValueError("scenario")
    events=[parse_fixture(f"LAB32|{now}|{CATALOG[code][0]}|{code}|{count}") for code,count in scenarios[name]]
    return Batch(schema_version=1,sequence=sequence,mode="synthetic",events=events)

def correlate(rows,now,coverage,enabled=True,mode="synthetic"):
    """Ventanas por hora de recepción; no atribuye actores ni prueba ataques."""
    auth={"linux_auth_failure","postgres_auth_failure","application_auth_failure"}
    coverage=bool(coverage and mode=="synthetic")
    def select(codes,window):
        return [r for r in rows if r["code"] in codes and 0<=now-r["received"]<=window
                and (mode=="synthetic" or 0<=now-r["observed"]<=window)]
    out={}
    def emit(rule,matching,present,severity,value,threshold):
        state="inactive" if not enabled else "present" if present else "clear" if coverage else "unknown"
        refs=sorted(matching,key=lambda r:r["event_no"],reverse=True)
        last=refs[0] if refs else None
        out[rule]={"rule":rule,"policy_revision":1,"signal":state,"severity":severity if state=="present" else "info",
                   "sample_no":last["event_no"] if last else 0,"received":last["received"] if last else None,
                   "observed_at":last["observed"] if last else None,"mode":mode,"evaluated_at":now,
                   "value":value,"threshold":threshold,"source":"siem","coverage":bool(coverage),
                   "event_refs":[r["event_no"] for r in refs[:10]]}
    recent=select(auth,120);n=sum(r["count"] for r in recent)
    emit("siem_auth_burst",recent,n>=5,"critical" if n>=12 else "warning",n,{"window_seconds":120,"warning":5,"critical":12})
    recent=select({"nginx_http_5xx"},120);n=sum(r["count"] for r in recent)
    emit("siem_http_errors",recent,n>=5,"critical" if n>=20 else "warning",n,{"window_seconds":120,"warning":5,"critical":20})
    multi=select(auth,300);sources=sorted({r["source"] for r in multi});n=sum(r["count"] for r in multi)
    emit("siem_multi_source_auth",multi,len(sources)>=2 and n>=3,"warning",{"sources":sources,"count":n},{"window_seconds":300,"sources":2,"count":3})
    mixed=select({"linux_config_change","docker_service_stopped"},300);codes=sorted({r["code"] for r in mixed})
    emit("siem_change_service",mixed,len(codes)==2,"warning",codes,{"window_seconds":300,"codes":2})
    return out
