"""Orden por UTC; conflicto conservado, no inferencia causal."""
from utc import parse
def merge(events):
    seen={}; conflicts=[]; duplicate=0
    for e in events:
        key=(e["tenant"],e["key"])
        if key in seen:
            if seen[key]["hash"]==e["hash"]: duplicate+=1
            else: conflicts.append((key,e["hash"]))
        else: seen[key]=e
    rows=sorted(seen.values(),key=lambda e:(parse(e["t"]),e["tenant"],e["key"]))
    return {"events":rows,"duplicate":duplicate,"conflicts":conflicts}
