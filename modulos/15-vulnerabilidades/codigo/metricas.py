"""Backlog y SLA con universo fijo; registro ficticio, sin promesas normativas."""
from dataclasses import dataclass
from datetime import datetime,timedelta,timezone
T0=datetime(2026,12,20,12,tzinfo=timezone.utc)
@dataclass(frozen=True)
class Fila:
    id:str
    abierta:datetime
    plazo:datetime
    cierre:datetime|None
    excepcion:datetime|None
    evidencia_cierre:str|None
def resumen(universo,filas,corte):
    if corte.utcoffset() is None:raise ValueError("corte")
    if len(set(universo))!=len(universo) or len({f.id for f in filas})!=len(filas):raise ValueError("duplicado")
    if not {f.id for f in filas}<=set(universo):raise ValueError("fuera")
    n={"universo":len(universo),"sin_ficha":len(universo)-len(filas),"abiertos":0,"vencidos":0,"cerrados":0,"cerrados_en_plazo":0,"excepcion_vigente":0}
    for f in filas:
        if any(t.utcoffset() is None for t in (f.abierta,f.plazo,f.cierre,f.excepcion) if t is not None) or f.abierta>corte or f.plazo<f.abierta or (f.cierre is not None and not f.abierta<=f.cierre<=corte):raise ValueError("tiempo")
        if f.cierre and f.evidencia_cierre:
            n["cerrados"]+=1;n["cerrados_en_plazo"]+=f.cierre<=f.plazo
        else:
            n["abiertos"]+=1;n["vencidos"]+=corte>=f.plazo
            n["excepcion_vigente"]+=bool(f.excepcion and f.excepcion>corte)
    n["cumplimiento_cerrados"]=n["cerrados_en_plazo"]/n["cerrados"] if n["cerrados"] else None
    return n
def ejemplo():
    a=T0-timedelta(days=10);p=T0-timedelta(days=2)
    return ["L1","L2","L3","L4"],[Fila("L1",a,p,None,T0+timedelta(days=1),None),Fila("L2",a,p,p,None,"E1"),Fila("L3",a,p,T0,None,None)]
def demo():return resumen(*ejemplo(),T0)
if __name__=="__main__":print(demo())
