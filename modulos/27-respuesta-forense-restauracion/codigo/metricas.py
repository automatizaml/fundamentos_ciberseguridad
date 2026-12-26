"""Métricas definidas por caso/denominador, timestamps UTC."""
from utc import parse
def times(cases):
    valid=[];unknown=0
    for c in cases:
        if not c.get("detected") or not c.get("acknowledged"): unknown+=1;continue
        d=(parse(c["acknowledged"])-parse(c["detected"])).total_seconds()
        if d<0: unknown+=1
        else: valid.append(d)
    return {"n":len(valid),"unknown":unknown,"mean_ack_seconds":sum(valid)/len(valid) if valid else None,"max_ack_seconds":max(valid) if valid else None}
