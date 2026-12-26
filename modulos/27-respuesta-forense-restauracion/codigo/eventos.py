"""Normalización de registros ficticios y vinculación al origen registrado."""
from huella import sha,canonical
from utc import parse
def project(event,binding):
    if event.get("tenant",binding["tenant"])!=binding["tenant"] or event.get("source")!=binding["source"]: raise ValueError("scope")
    for k in ("tenant","asset","sensor","source"):
        if not isinstance(binding.get(k),str) or not binding[k]: raise ValueError("binding")
    for k in ("event_id","kind","outcome"):
        if not isinstance(event.get(k),str) or not event[k]: raise ValueError(k)
    if event["outcome"] not in {"allowed","denied","observed","error","unknown"}: raise ValueError("outcome")
    return {"key":sha(canonical([binding["tenant"],binding["sensor"],event["event_id"]])),
        "tenant":binding["tenant"],"asset":binding["asset"],"sensor":binding["sensor"],"source":binding["source"],
        "t":parse(event["timestamp"]).isoformat(),"received":parse(event["received"]).isoformat(),
        "kind":event["kind"],"outcome":event["outcome"],"hash":sha(canonical(event)),
        "request_id":event.get("request_id") if isinstance(event.get("request_id"),str) else None}
