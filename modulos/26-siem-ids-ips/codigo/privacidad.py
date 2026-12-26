"""Minimización allowlist; no anonimización ni sanitización universal."""
def project(e):
    allowed={"event_id","timestamp","event_type","outcome","asset","request_id"}
    return {k:v for k,v in e.items() if k in allowed and isinstance(v,(str,int)) and not isinstance(v,bool)}
