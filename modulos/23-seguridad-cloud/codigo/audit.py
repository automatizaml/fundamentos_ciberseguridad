"""Cadena SHA256 de eventos sintéticos con checkpoint externo esperado."""
import json,hashlib,copy
GENESIS="0"*64
def h(e):return hashlib.sha256(json.dumps(e,sort_keys=True,separators=(",",":")).encode()).hexdigest()
def chain(events):
    out=[];prev=GENESIS
    for i,e in enumerate(events,1):
        record={"seq":i,"prev":prev,"event":e.copy()};prev=h(record);out.append(record|{"hash":prev})
    return out,prev
def verify(records,checkpoint):
    prev=GENESIS
    for i,r in enumerate(records,1):
        if set(r)!={"seq","prev","event","hash"} or r["seq"]!=i or r["prev"]!=prev:return False
        if h({k:r[k] for k in ("seq","prev","event")})!=r["hash"]:return False
        prev=r["hash"]
    return prev==checkpoint
def demo():
    a,tip=chain([{"actor":"aula","action":"read"},{"actor":"aula","action":"deploy"}])
    tampered=copy.deepcopy(a);tampered[0]["event"]["action"]="otro"
    return {"ok":verify(a,tip),"alterado":verify(tampered,tip),"truncado":verify(a[:1],tip),"reordenado":verify(a[::-1],tip)}
if __name__=="__main__":print(demo())
