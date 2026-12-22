"""Cardinalidad del producto cartesiano y del conjunto observado."""
from math import prod
def theoretical(labels):
    if not labels or any(not v or len(v)!=len(set(v)) for v in labels.values()):raise ValueError("dominio")
    return prod(map(len,labels.values()))
def observed(rows,keys):
    if len(keys)!=len(set(keys)) or not keys:raise ValueError("dimensiones")
    return len({tuple(r[k] for k in keys) for r in rows})
def demo():
    rows=[{"service":"api","status":"2xx","request":str(i)} for i in range(100)]
    return {"bounded":observed(rows,["service","status"]),"unbounded":observed(rows,["service","status","request"]),"product":theoretical({"service":["api","db"],"env":["dev","prod"],"status":["2xx","4xx","5xx"]})}
if __name__=="__main__":print(demo())
