"""Contrato de telemetría acotado. Sin comandos, rutas, logs, IP, nombres ni secretos."""
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, StrictInt

PERIOD=30
STALE=180
HISTORY=48
CLOCK_SKEW=300
AgentState=Literal["active","not_active","unknown"]

class Closed(BaseModel):
    model_config=ConfigDict(extra="forbid",strict=True)
class Services(Closed):
    ssh:AgentState
    nginx:AgentState
    postgres:AgentState
    docker:AgentState
class Telemetry(Closed):
    schema_version:Literal[1]
    sequence:StrictInt=Field(ge=1,le=2_000_000_000)
    observed_at:StrictInt=Field(ge=0,le=4_102_444_800)
    mode:Literal["synthetic","local_vm"]
    uptime_seconds:StrictInt|None=Field(ge=0,le=315_360_000)
    cpu_count:StrictInt|None=Field(ge=1,le=4096)
    load_per_cpu_pct:StrictInt|None=Field(ge=0,le=10000)
    memory_used_pct:StrictInt|None=Field(ge=0,le=100)
    disk_used_pct:StrictInt|None=Field(ge=0,le=100)
    ssh_password_auth:Literal["enabled","disabled","unknown"]
    cert_days_remaining:StrictInt|None=Field(ge=-3650,le=3650)
    services:Services

def findings(payload):
    """Reglas pedagógicas versionables; no detección de intrusión ni CVE."""
    out=[]
    def add(code,severity): out.append({"code":code,"severity":severity})
    disk=payload["disk_used_pct"]; memory=payload["memory_used_pct"]; load=payload["load_per_cpu_pct"]
    cert=payload["cert_days_remaining"]
    if disk is not None and disk>=85: add("disk_capacity","critical" if disk>=95 else "warning")
    if memory is not None and memory>=85: add("memory_pressure","warning")
    if load is not None and load>=150: add("load_pressure","warning")
    if cert is not None and cert<=14: add("certificate_expiry","critical" if cert<=0 else "warning")
    if payload["ssh_password_auth"]=="enabled": add("ssh_password_auth","warning")
    if any(payload[k] is None for k in ("load_per_cpu_pct","memory_used_pct","disk_used_pct")):
        add("metrics_unknown","info")
    return out

def classify(enabled,last_received,payload,now):
    if not enabled: return "disabled",[]
    if not last_received or payload is None: return "pending",[]
    f=findings(payload)
    if now-last_received>STALE: return "stale",f
    if any(x["severity"]=="critical" for x in f): return "critical",f
    if f: return "attention",f
    return "reported",[]
