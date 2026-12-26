"""Cadena hash para detectar alteración relativa a una raíz/head confiable."""
from huella import sha,canonical
from utc import parse
def chain(rows):
    prev="0"*64; result=[]; last=None
    for i,e in enumerate(rows):
        if set(e)!={"event_id","artifact","actor","action","timestamp"} or any(not isinstance(v,str) or not v for v in e.values()): raise ValueError("record")
        timestamp=parse(e["timestamp"])
        if last and timestamp<last: raise ValueError("time order")
        if any(x["data"]["event_id"]==e["event_id"] for x in result): raise ValueError("duplicate")
        payload={"seq":i,"prev":prev,"data":dict(e)}
        head=sha(canonical(payload)); result.append(payload|{"hash":head});prev=head;last=timestamp
    return result,prev
def validate(records,expected_head):
    try:
        rebuilt,head=chain([r["data"] for r in records])
        return rebuilt==records and head==expected_head
    except (KeyError,ValueError,TypeError): return False
