"""Unión temporal de señales EPSS/KEV ficticias, sin APIs ni datos actuales."""
from dataclasses import dataclass
from datetime import datetime,timedelta,timezone
from decimal import Decimal as D
T0=datetime(2026,12,20,12,tzinfo=timezone.utc)
@dataclass(frozen=True)
class EPSS:
    id:str
    p:D
    percentil:D
    fecha:datetime
    version:str
    evidencia:str
@dataclass(frozen=True)
class KEV:
    ids:frozenset
    fecha:datetime
    completo:bool
    evidencia:str
def evaluar(id,eps,kev,corte,edad):
    if corte.utcoffset() is None or edad<timedelta(0):raise ValueError("tiempo")
    def fresca(d):
        if d.utcoffset() is None or d>corte:raise ValueError("fecha")
        return corte-d<=edad
    p=percentil=None
    if eps is not None and eps.id==id:
        if any(not x.is_finite() or not D(0)<=x<=D(1) for x in (eps.p,eps.percentil)):raise ValueError("EPSS")
        if fresca(eps.fecha) and eps.version and eps.evidencia:p,percentil=eps.p,eps.percentil
    k=None
    if kev is not None and fresca(kev.fecha) and kev.evidencia:
        if id in kev.ids:k=True
        elif kev.completo:k=False
    return {"epss":p,"percentil":percentil,"kev":k}
def ejemplo():return EPSS("LAB-0001",D(".08"),D(".94"),T0,"modelo-sim","E1"),KEV(frozenset({"LAB-0001"}),T0,True,"E2")
def demo():return evaluar("LAB-0001",*ejemplo(),T0,timedelta(days=2))
if __name__=="__main__":print(demo())
