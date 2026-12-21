"""Implementación original de fórmulas CVSS 3.1, FIRST §7; Decimal y redondeo."""
from decimal import Decimal as D, localcontext, ROUND_HALF_UP
BASE={"AV":"NALP","AC":"LH","PR":"NLH","UI":"NR","S":"UC","C":"HLN","I":"HLN","A":"HLN"}
TEMP={"E":"XHFPU","RL":"XUWTO","RC":"XCRU"}
ENV={**{k:"XHML" for k in ("CR","IR","AR")},**{"M"+k:"X"+v for k,v in BASE.items()}}
ALLOWED={**BASE,**TEMP,**ENV}
WEIGHTS={
 "AV":dict(zip("NALP",map(D,(".85",".62",".55",".2")))),
 "AC":dict(zip("LH",map(D,(".77",".44")))),
 "UI":dict(zip("NR",map(D,(".85",".62")))),
 "CIA":dict(zip("HLN",map(D,(".56",".22","0")))),
 "E":dict(zip("XHFPU",map(D,("1","1",".97",".94",".91")))),
 "RL":dict(zip("XUWTO",map(D,("1","1",".97",".96",".95")))),
 "RC":dict(zip("XCRU",map(D,("1","1",".96",".92")))),
 "REQ":dict(zip("XHML",map(D,("1","1.5","1",".5"))))}
V="CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"
def parse(vector):
    parts=vector.split("/")
    if parts[0]!="CVSS:3.1":raise ValueError("versión")
    out={}
    for p in parts[1:]:
        if p.count(":")!=1:raise ValueError("sintaxis")
        k,v=p.split(":")
        if k in out or k not in ALLOWED or v not in tuple(ALLOWED[k]):raise ValueError("métrica")
        out[k]=v
    if not BASE.keys()<=out.keys():raise ValueError("base incompleta")
    return {k:out.get(k,"X") for k in ALLOWED}
def roundup(x):
    # Apéndice A: estabilización a cinco decimales y techo a décimas.
    i=int((x*100000).to_integral_value(rounding=ROUND_HALF_UP))
    return D((i+9999)//10000)/10
def pr(value,scope):
    return D({"N":".85","L":".62" if scope=="U" else ".68","H":".27" if scope=="U" else ".5"}[value])
def factor(m,k):return WEIGHTS[k][m[k]]
def trace(vector):
    m=parse(vector)
    with localcontext() as ctx:
        ctx.prec=70
        iss=1
        for k in "CIA":iss*=1-WEIGHTS["CIA"][m[k]]
        iss=1-iss;s=m["S"]
        impact=D("6.42")*iss if s=="U" else D("7.52")*(iss-D(".029"))-D("3.25")*(iss-D(".02"))**15
        explo=D("8.22")*factor(m,"AV")*factor(m,"AC")*pr(m["PR"],s)*factor(m,"UI")
        def base(i,e,s):
            return D(0) if i<=0 else roundup(min(D(10),(i+e)*(D("1.08") if s=="C" else 1)))
        b=base(impact,explo,s)
        t=factor(m,"E")*factor(m,"RL")*factor(m,"RC")
        eff={k:(m["M"+k] if m["M"+k]!="X" else m[k]) for k in BASE}
        miss=1
        for k in "CIA":miss*=1-WEIGHTS["CIA"][eff[k]]*WEIGHTS["REQ"][m[k+"R"]]
        miss=min(1-miss,D(".915"));ms=eff["S"]
        mi=D("6.42")*miss if ms=="U" else D("7.52")*(miss-D(".029"))-D("3.25")*(miss*D(".9731")-D(".02"))**13
        me=D("8.22")*factor(eff,"AV")*factor(eff,"AC")*pr(eff["PR"],ms)*factor(eff,"UI")
        return {"ISS":iss,"impacto":impact,"explotabilidad":explo,"base":b,"temporal":roundup(b*t),"MISS":miss,"impacto_mod":mi,"explotabilidad_mod":me,"ambiental":roundup(base(mi,me,ms)*t)}
def severidad(score):
    if not D(0)<=score<=D(10):raise ValueError("score")
    return "ninguna" if score==0 else "baja" if score<D(4) else "media" if score<D(7) else "alta" if score<D(9) else "critica"
def demo():
    d=trace(V+"/E:F/RL:O/RC:C/CR:H/MAV:L")
    return {k:str(round(v,4)) for k,v in d.items()}
if __name__=="__main__":print(demo())
