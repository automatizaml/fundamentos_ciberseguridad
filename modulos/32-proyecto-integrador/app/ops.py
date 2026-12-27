"""Operación y gate de aula: métricas, aceptación, controles estáticos. Ninguna acción real."""
from datetime import datetime, timezone
import json
import re
from pathlib import Path
import yaml

ROOT=Path(__file__).resolve().parents[1]

def instant(s):
    d=datetime.fromisoformat(s)
    if not d.tzinfo: raise ValueError("zona requerida")
    return d.astimezone(timezone.utc)

def slo(total,good,target):
    if type(total) is not int or type(good) is not int or not 0<=good<=total or not 0<target<=1:
        raise ValueError("datos inválidos")
    if total==0:return {"status":"NO_DATA"}
    allowed=total*(1-target)
    used=total-good
    return {"status":"OK" if used<=allowed+1e-9 else "BREACH","ratio":good/total,
            "allowed_errors":round(allowed,6),"used_errors":used,
            "burn":round(used/allowed,6) if allowed>0 else None}

def recovery(outage, recovered, checkpoint, rto_sec, rpo_sec, functional):
    a,b,c=map(instant,(outage,recovered,checkpoint))
    if not c<=a<=b or rto_sec<=0 or rpo_sec<0:raise ValueError("cronología/objetivos")
    rto=(b-a).total_seconds();rpo=(a-c).total_seconds()
    return {"rto_observed":rto,"rpo_observed":rpo,"status":"PASA_MODELO" if functional is True and rto<=rto_sec and rpo<=rpo_sec else "HOLD"}

def incident(previous,event,owner):
    transitions={"detected":{"triaged"},"triaged":{"contained","false_positive"},
                 "contained":{"recovered"},"recovered":{"reviewed"}}
    return "CANDIDATE" if owner and event in transitions.get(previous,set()) else "HOLD"

def gate(required, observations, now):
    """No legal approval/deployment. Missing, stale, failed, simulated evidence => hold."""
    if len(required)!=len(set(required)) or set(observations)-set(required): raise ValueError("criterios ambiguos")
    today=instant(now);pending={}
    for name in required:
        r=observations.get(name)
        if not r:pending[name]="MISSING";continue
        if r.get("status")!="PASS":pending[name]=r.get("status","UNKNOWN");continue
        digest=r.get("sha256","")
        if not isinstance(digest,str) or not re.fullmatch(r"[a-f0-9]{64}",digest) or not r.get("owner"):
            pending[name]="NO_EVIDENCE";continue
        if r.get("scope")!="required":pending[name]="WRONG_SCOPE";continue
        try:
            stamp=instant(r["at"])
            valid=instant(r["until"])
        except (ValueError,KeyError,TypeError):pending[name]="INVALID_DATE";continue
        if not stamp<=today<=valid:pending[name]="STALE_OR_FUTURE"
    return {"status":"HOLD" if pending or not required else "HUMAN_REVIEW_REQUIRED","pending":pending}

def compose_findings(spec):
    """Inspección cerrada del YAML base; no evalúa configuración renderizada ni daemon."""
    result=[];services=spec.get("services",{})
    for name in ("api","edge"):
        c=services.get(name,{})
        if c.get("privileged",False):result.append(name+":privileged")
        if c.get("read_only") is not True:result.append(name+":rootfs")
        if "ALL" not in c.get("cap_drop",[]):result.append(name+":caps")
        if "no-new-privileges:true" not in c.get("security_opt",[]):result.append(name+":nnp")
        if c.get("network_mode")=="host":result.append(name+":hostnet")
        if c.get("user","") in ("","0","root","0:0"):result.append(name+":user")
        if any("docker.sock" in str(v) for v in c.get("volumes",[])):result.append(name+":socket")
    if services.get("api",{}).get("ports"):result.append("api:published")
    if services.get("edge",{}).get("ports")!=["127.0.0.1:8443:8443"]:result.append("edge:binding")
    if spec.get("networks",{}).get("private",{}).get("internal") is not True:result.append("private:egress")
    return sorted(result)

def main():
    spec=yaml.safe_load((ROOT/"compose.yaml").read_text())
    fixture=json.loads((ROOT/"fixtures/ops.json").read_text())
    result={"compose_static_findings":compose_findings(spec),
            "slo":slo(**fixture["slo"]),"recovery":recovery(**fixture["recovery"]),
            "gate":gate(**fixture["gate"])}
    print(json.dumps(result,indent=2))
if __name__=="__main__":main()
