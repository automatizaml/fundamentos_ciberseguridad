"""Contrato cerrado de eventos sintéticos. No representa ECS ni OCSF completos."""
import datetime as dt
import hashlib
import json

def utc(s):
    if not isinstance(s,str):
        raise ValueError("timestamp")
    t=dt.datetime.fromisoformat(s.replace("Z","+00:00"))
    if t.tzinfo is None or t.utcoffset() is None:
        raise ValueError("timezone required")
    return t.astimezone(dt.timezone.utc)

def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)

def digest(obj):
    return hashlib.sha256(canonical(obj).encode()).hexdigest()

def normalize(source, event, binding, received):
    # Identidad y tenant del canal registrado, no afirmaciones del payload.
    if source not in {"app","wazuh","eve"} or binding.get("source")!=source:
        raise ValueError("binding")
    for k in ("tenant","asset","sensor"):
        if not isinstance(binding.get(k),str) or not binding[k]:
            raise ValueError(k)
    if event.get("tenant") not in (None,binding["tenant"]):
        raise ValueError("tenant conflict")
    t=utc(event["timestamp"]); r=utc(received)
    if source=="app":
        kind=event["event_type"]; outcome=event["outcome"]
        if kind not in {"auth","access","canary"} or outcome not in {"denied","allowed","ok"}:
            raise ValueError("app profile")
    elif source=="wazuh":
        kind="host_alert"; outcome="observed"
        if not isinstance(event.get("rule"),dict): raise ValueError("rule")
    else:
        kind=event["event_type"]; outcome="observed"
        if kind not in {"alert","flow","stats","dns","tls"}: raise ValueError("eve profile")
    seq=event.get("event_id")
    if not isinstance(seq,str) or not seq: raise ValueError("stable synthetic id")
    return dict(id=digest([binding["tenant"],binding["sensor"],seq]),tenant=binding["tenant"],
        asset=binding["asset"],sensor=binding["sensor"], source=source, kind=kind, outcome=outcome,
        timestamp=t.isoformat(),received=r.isoformat(),payload_hash=digest(event))
