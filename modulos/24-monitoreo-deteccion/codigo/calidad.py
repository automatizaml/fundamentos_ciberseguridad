"""Medidas de cobertura, latencia, loss y freshness sobre fuente de aula."""
def measure(expected,seen,now,max_age):
    if expected<0 or max_age<0 or any(t>now for _,t in seen):raise ValueError("rango")
    unique={eid:t for eid,t in seen}
    if len(unique)>expected:raise ValueError("universo")
    return {"coverage":len(unique)/expected if expected else None,
            "duplicates":len(seen)-len(unique),"missing":expected-len(unique),
            "fresh":bool(unique) and now-max(unique.values())<=max_age}
def demo():return measure(4,[("a",90),("a",90),("b",97)],100,10)
if __name__=="__main__":print(demo())
