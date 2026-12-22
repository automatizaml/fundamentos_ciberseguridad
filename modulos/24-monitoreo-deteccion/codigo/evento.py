"""Contrato de evento de aula: campos y dominios cerrados; no datos reales."""
import json
from datetime import datetime, timezone

BASE = dict(event_id="evt-1", source="api", action="document.read", outcome="denied",
            event_time="2026-12-22T10:00:00Z", ingest_time="2026-12-22T10:00:02Z",
            actor="actor-a", tenant="tenant-a", trace_id="trace-a")
FIELDS = set(BASE)
def parse_time(s):
    if not isinstance(s,str) or not s.endswith("Z"):
        raise ValueError("UTC explícito requerido")
    return datetime.fromisoformat(s[:-1]+"+00:00")
def validate(e):
    if not isinstance(e,dict) or set(e)!=FIELDS:
        raise ValueError("esquema")
    if e["source"] not in {"api","proxy","db","auth","worker"} or e["outcome"] not in {"success","denied","error"}:
        raise ValueError("dominio")
    for k in FIELDS-{"event_time","ingest_time"}:
        if not isinstance(e[k],str) or len(e[k])>64 or not e[k] or not all(c.isascii() and (c.isalnum() or c in "-_.") for c in e[k]):
            raise ValueError(k)
    parse_time(e["event_time"]);parse_time(e["ingest_time"])
    return e.copy()
def serialize(e):
    return json.dumps(validate(e),sort_keys=True,separators=(",",":"))
def demo():
    return {"evento":serialize(BASE),"latencia_seg":(parse_time(BASE["ingest_time"])-parse_time(BASE["event_time"])).total_seconds()}
if __name__=="__main__": print(demo())
