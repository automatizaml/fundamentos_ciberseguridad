"""Evaluación de probabilidades sintéticas, no reproduce el modelo EPSS."""
from dataclasses import dataclass
from decimal import Decimal as D
@dataclass(frozen=True)
class Fila:
    id:str
    p:D
    y:int

def validar(rows):
    if len({r.id for r in rows})!=len(rows):raise ValueError("duplicado")
    if any(not r.p.is_finite() or not D(0)<=r.p<=D(1) or type(r.y) is not int or r.y not in (0,1) for r in rows):raise ValueError("dato")
def ratio(n,d):return D(n)/D(d) if d else None
def evaluar(rows,umbral):
    validar(rows)
    if not umbral.is_finite() or not D(0)<=umbral<=D(1):raise ValueError("umbral")
    tp=sum(r.p>=umbral and r.y==1 for r in rows);fp=sum(r.p>=umbral and r.y==0 for r in rows)
    tn=sum(r.p<umbral and r.y==0 for r in rows);fn=sum(r.p<umbral and r.y==1 for r in rows)
    return {"tp":tp,"fp":fp,"tn":tn,"fn":fn,"cobertura":ratio(tp,tp+fn),"precision":ratio(tp,tp+fp),"esfuerzo":ratio(tp+fp,len(rows)),"brier":ratio(sum((r.p-r.y)**2 for r in rows),len(rows)),"esperados":sum((r.p for r in rows),D(0))}
def calibracion(rows,limites):
    validar(rows)
    if len(limites)<2 or limites[0]!=0 or limites[-1]!=1 or any(a>=b for a,b in zip(limites,limites[1:])):raise ValueError("intervalos")
    out=[]
    for a,b in zip(limites,limites[1:]):
        x=[r for r in rows if a<=r.p and (r.p<b or b==1 and r.p==1)]
        out.append((a,b,len(x),ratio(sum(r.p for r in x),len(x)),ratio(sum(r.y for r in x),len(x))))
    return out
def ejemplo():return [Fila(f"L{i}",D(p),y) for i,(p,y) in enumerate([(".80",1),(".60",0),(".40",1),(".20",0),(".10",0),(".05",1),(".02",0),(".01",0)],1)]
def demo():return evaluar(ejemplo(),D(".4"))
if __name__=="__main__":print(demo())
