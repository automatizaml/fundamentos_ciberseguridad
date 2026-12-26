"""Exportación mínima por allowlist; no anonimización."""
def minimize(e):
    allowed={"event_id","timestamp","kind","outcome","request_id","tenant","asset"}
    return {k:v for k,v in e.items() if k in allowed and isinstance(v,str) and len(v)<=128}
