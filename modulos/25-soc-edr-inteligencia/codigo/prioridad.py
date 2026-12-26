"""Puntaje ordinal transparente de triage, no probabilidad ni CVSS."""
def score(impact,confidence,criticality,exposure,active):
    values=(impact,confidence,criticality,exposure)
    if any(type(v)!=int or not 0<=v<=4 for v in values) or type(active)!=bool:raise ValueError("domain")
    n=impact*3+confidence*2+criticality*2+exposure+int(active)*4
    return {"score":n,"queue":"P1" if active and impact>=3 else "P2" if n>=21 else "P3" if n>=10 else "P4"}
def demo():return {"critical":score(4,2,4,3,True),"uncertain":score(2,1,1,2,False),"low":score(1,0,0,0,False)}
if __name__=="__main__":print(demo())
