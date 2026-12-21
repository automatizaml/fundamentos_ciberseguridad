"""Conserva observaciones por fuente, diferencia contradicción y duplicado."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Obs:
    activo:str
    build:str
    componente:str
    aviso:str
    fuente:str
    estado:str
    evidencia:str
def agrupar(rows):
    out={}
    for r in rows:
        if r.estado not in {"candidato","afectado","no_afectado","indeterminado"} or not all([r.activo,r.build,r.componente,r.aviso,r.fuente,r.evidencia]):raise ValueError("observación")
        out.setdefault((r.activo,r.build,r.componente,r.aviso),set()).add((r.fuente,r.estado,r.evidencia))
    result={}
    for k,x in out.items():
        states={e[1] for e in x}
        estado="conflicto" if {"afectado","no_afectado"}<=states else "afectado" if "afectado" in states else "no_afectado" if "no_afectado" in states else "indeterminado"
        result[k]={"estado":estado,"observaciones":tuple(sorted(x))}
    return result
def ejemplo():
    a=Obs("VM1","B1","lib","LAB-0001","fuente-a","candidato","E1")
    return [a,a,Obs("VM1","B1","lib","LAB-0001","fuente-b","afectado","E2"),Obs("VM1","B1","lib","LAB-0001","fuente-c","no_afectado","E3")]
def demo():return agrupar(ejemplo())
if __name__=="__main__":print(demo())
