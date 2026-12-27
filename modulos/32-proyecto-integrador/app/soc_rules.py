"""Reglas declarativas cerradas; no ejecutan expresiones ni código proporcionado por usuarios."""
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, StrictInt, model_validator

Rule=Literal["disk_capacity","memory_pressure","load_pressure","certificate_expiry",
             "ssh_password_auth","metrics_unknown","agent_stale","required_service","multiple_signals"]
RULES=("disk_capacity","memory_pressure","load_pressure","certificate_expiry",
       "ssh_password_auth","metrics_unknown","agent_stale","required_service","multiple_signals")
Unit=Literal["ssh","nginx","postgres","docker"]
SEVERITY={"info":0,"warning":1,"critical":2}
class Rules(BaseModel):
    model_config=ConfigDict(extra="forbid",strict=True)
    enabled:list[Rule]=Field(default_factory=lambda:list(RULES),max_length=len(RULES))
    disk_warning:StrictInt=Field(default=85,ge=50,le=98)
    disk_critical:StrictInt=Field(default=95,ge=51,le=100)
    memory_warning:StrictInt=Field(default=85,ge=50,le=100)
    load_warning:StrictInt=Field(default=150,ge=100,le=1000)
    certificate_warning_days:StrictInt=Field(default=14,ge=1,le=90)
    stale_seconds:StrictInt=Field(default=180,ge=90,le=3600)
    correlation_min:StrictInt=Field(default=2,ge=2,le=4)
    required_services:list[Unit]=Field(default_factory=list,max_length=4)
    @model_validator(mode="after")
    def consistent(self):
        if self.disk_critical<=self.disk_warning or len(set(self.enabled))!=len(self.enabled) or len(set(self.required_services))!=len(self.required_services):
            raise ValueError("inconsistent rules")
        return self

def evaluate(config,revision,asset,now):
    """Función pura. Lo desconocido no es sano; sólo datos frescos prueban clear."""
    sample=asset["payload"];received=asset["received"];fresh=bool(sample is not None and received and 0<=now-received<=config.stale_seconds)
    out={}
    def emit(code,signal,severity,value,threshold):
        if not asset["enabled"] or code not in config.enabled: signal="inactive"
        if signal!="present": severity="info"
        out[code]={"rule":code,"policy_revision":revision,"signal":signal,"severity":severity,
                   "sample_no":asset["sample_no"],"received":received or None,
                   "observed_at":sample["observed_at"] if sample else None,"mode":sample["mode"] if sample else None,
                   "evaluated_at":now,"value":value,"threshold":threshold}
    age=now-received if received and now>=received else None
    emit("agent_stale","unknown" if age is None else "present" if age>config.stale_seconds else "clear",
         "warning",age,config.stale_seconds)
    def metric(code,key,warn,critical=None,low=False):
        v=sample[key] if fresh else None
        limit={"warning":warn,"critical":critical,"direction":"low" if low else "high"}
        pred=lambda x,b: x<=b if low else x>=b
        if v is None: emit(code,"unknown","info",None,limit)
        elif critical is not None and pred(v,critical): emit(code,"present","critical",v,limit)
        elif pred(v,warn): emit(code,"present","warning",v,limit)
        else: emit(code,"clear","info",v,limit)
    metric("disk_capacity","disk_used_pct",config.disk_warning,config.disk_critical)
    metric("memory_pressure","memory_used_pct",config.memory_warning)
    metric("load_pressure","load_per_cpu_pct",config.load_warning)
    metric("certificate_expiry","cert_days_remaining",config.certificate_warning_days,0,True)
    ssh=sample["ssh_password_auth"] if fresh else "unknown"
    emit("ssh_password_auth","unknown" if ssh=="unknown" else "present" if ssh=="enabled" else "clear","warning",ssh,"disabled")
    missing=[k for k in ("disk_used_pct","memory_used_pct","load_per_cpu_pct") if fresh and sample[k] is None]
    emit("metrics_unknown","unknown" if not fresh else "present" if missing else "clear","info",missing,"non_null")
    required=config.required_services
    states={u:sample["services"][u] if fresh else "unknown" for u in required}
    signal="inactive" if not required else "present" if "not_active" in states.values() else "unknown" if "unknown" in states.values() else "clear"
    emit("required_service",signal,"warning",states,required)
    # El agrupamiento no afirma causalidad, intrusión ni riesgo cuantificado.
    candidates=[out[k] for k in ("disk_capacity","memory_pressure","load_pressure","certificate_expiry","ssh_password_auth","required_service")]
    active=[x["rule"] for x in candidates if x["signal"]=="present"]
    unknown=sum(x["signal"]=="unknown" for x in candidates)
    critical=sum(x["signal"]=="present" and x["severity"]=="critical" for x in candidates)
    signal="present" if len(active)>=config.correlation_min else "unknown" if len(active)+unknown>=config.correlation_min else "clear"
    emit("multiple_signals",signal,"critical" if critical>=2 else "warning",active,config.correlation_min)
    return out
