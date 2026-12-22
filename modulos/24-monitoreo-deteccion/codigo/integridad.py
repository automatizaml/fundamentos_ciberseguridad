"""Cadena SHA-256 con checkpoint confiable externo simulado; no firma ni WORM."""
import hashlib,json
def digest(seq,prev,payload):
    return hashlib.sha256(json.dumps([seq,prev,payload],sort_keys=True,separators=(",",":")).encode()).hexdigest()
def make(events):
    out=[];prev="0"*64
    for i,p in enumerate(events,1):
        h=digest(i,prev,p);out.append((i,prev,p,h));prev=h
    return out,(len(out),prev)
def verify(rows,checkpoint):
    prev="0"*64
    for i,(seq,old,p,h) in enumerate(rows,1):
        if seq!=i or old!=prev or digest(i,prev,p)!=h:return False
        prev=h
    return checkpoint==(len(rows),prev)
def demo():
    rows,cp=make(["evt-a","evt-b","evt-c"])
    rew,_=make(["evt-x","evt-b","evt-c"])
    return {"intacto":verify(rows,cp),"truncado":verify(rows[:-1],cp),"reconstruido":verify(rew,cp)}
if __name__=="__main__":print(demo())
