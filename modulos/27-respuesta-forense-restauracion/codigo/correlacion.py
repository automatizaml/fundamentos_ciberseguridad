"""Asociaciones candidatas por tenant, request_id confiable y ventana temporal."""
from utc import parse
def join(left,right,max_seconds):
    if max_seconds<0: raise ValueError("window")
    return [(a["key"],b["key"]) for a in left for b in right
        if a["tenant"]==b["tenant"] and a.get("request_id") and a["request_id"]==b.get("request_id")
        and abs((parse(a["t"])-parse(b["t"])).total_seconds())<=max_seconds]
