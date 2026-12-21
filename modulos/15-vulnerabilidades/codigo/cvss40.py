"""Valida vectores CVSS 4.0 y clasifica MacroVector, no implementa score/interpolación."""
BASE={"AV":"NALP","AC":"LH","AT":"NP","PR":"NLH","UI":"NPA","VC":"HLN","VI":"HLN","VA":"HLN","SC":"HLN","SI":"HLN","SA":"HLN"}
THREAT={"E":"XAPU"}
ENV={**{k:"XHML" for k in ("CR","IR","AR")},**{"M"+k:"X"+v+("S" if k in ("SI","SA") else "") for k,v in BASE.items()}}
SUP={"S":"XNP","AU":"XNY","R":"XAUI","V":"XDC","RE":"XLMH","U":("X","Clear","Green","Amber","Red")}
ALLOWED={**BASE,**THREAT,**ENV,**SUP}
V="CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:L/VA:N/SC:N/SI:N/SA:N"
def parse(vector):
    parts=vector.split("/")
    if parts[0]!="CVSS:4.0":raise ValueError("versión")
    out={}; order=list(ALLOWED)
    j=-1
    for p in parts[1:]:
        if p.count(":")!=1:raise ValueError("sintaxis")
        k,v=p.split(":")
        if k not in ALLOWED or order.index(k)<=j or v not in tuple(ALLOWED[k]):raise ValueError("métrica u orden")
        j=order.index(k);out[k]=v
    if not BASE.keys()<=out.keys():raise ValueError("base incompleta")
    return {k:out.get(k,"X") for k in ALLOWED}
def nomenclatura(m):
    return "CVSS-B"+("T" if m["E"]!="X" else "")+("E" if any(m[k]!="X" for k in ENV) else "")
def efectivo(m):
    b={k:m["M"+k] if m["M"+k]!="X" else m[k] for k in BASE}
    b.update({k:m[k] if m[k]!="X" else "H" for k in ("CR","IR","AR")})
    b["E"]=m["E"] if m["E"]!="X" else "A"
    return b
def macrovector(m):
    b=efectivo(m)
    n=sum(b[k]=="N" for k in ("AV","PR","UI"))
    eq1=0 if n==3 else 1 if n and b["AV"]!="P" else 2
    eq2=0 if b["AC"]=="L" and b["AT"]=="N" else 1
    eq3=0 if b["VC"]==b["VI"]=="H" else 1 if "H" in [b[k] for k in ("VC","VI","VA")] else 2
    eq4=0 if b["SI"]=="S" or b["SA"]=="S" else 1 if "H" in [b[k] for k in ("SC","SI","SA")] else 2
    eq5={"A":0,"P":1,"U":2}[b["E"]]
    eq6=0 if any(b[k]=="H" and b[r]=="H" for k,r in (("VC","CR"),("VI","IR"),("VA","AR"))) else 1
    return "".join(map(str,(eq1,eq2,eq3,eq4,eq5,eq6)))
def analizar(vector):
    m=parse(vector)
    b=efectivo(m)
    return {"tipo":nomenclatura(m),"macro":macrovector(m),"sin_impactos":all(b[k]=="N" for k in ("VC","VI","VA","SC","SI","SA")),"score":None}
def demo():return analizar(V+"/E:P/CR:M")
if __name__=="__main__":print(demo())
