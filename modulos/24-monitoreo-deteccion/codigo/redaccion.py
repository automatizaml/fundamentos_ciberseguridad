"""Minimización por allowlist, pseudónimo HMAC efímero; no sanitizador universal."""
import hmac, hashlib, secrets
ALLOWED={"event_id","source","action","outcome","event_time","ingest_time","trace_id"}
def pseudonym(key,tenant,actor):
    if len(key)<16 or any("|" in s for s in (tenant,actor)):raise ValueError("dominio")
    return hmac.new(key,(tenant+"|"+actor).encode(),hashlib.sha256).hexdigest()[:24]
def minimize(e,key):
    from evento import validate,FIELDS
    safe={k:e[k] for k in FIELDS}
    validate(safe)
    out={k:safe[k] for k in ALLOWED}
    out["actor_ref"]=pseudonym(key,safe["tenant"],safe["actor"])
    out["tenant_ref"]=pseudonym(key,"tenant",safe["tenant"])
    return out
def demo():
    from evento import BASE
    key=secrets.token_bytes(32)
    a=minimize(BASE|{"document":"contenido ficticio","authorization":"valor de aula"},key)
    return {"campos":sorted(a),"misma_referencia":a==minimize(BASE,key),"cruce_distinto":a["actor_ref"]!=minimize(BASE|{"tenant":"tenant-b"},key)["actor_ref"]}
if __name__=="__main__":print(demo())
