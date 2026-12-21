"""Verificación documental de cambio y retest, sin operaciones de infraestructura."""
from dataclasses import dataclass
from datetime import datetime,timezone
T0=datetime(2026,12,20,12,tzinfo=timezone.utc)
@dataclass(frozen=True)
class Cambio:
    caso:str
    anterior:str
    nuevo:str
    autorizado:bool
    evidencia:str
    rollback_documentado:bool
@dataclass(frozen=True)
class Retest:
    caso:str
    build:str
    version_corregida:bool
    runtime_verificado:bool
    regresion:bool
    alcance_igual:bool
    evidencia:str
    fecha:datetime
def cerrar(c,r,corte):
    if corte.utcoffset() is None or r.fecha.utcoffset() is None or r.fecha>corte:raise ValueError("fecha")
    if not c.autorizado or not c.evidencia or not c.rollback_documentado:return "cambio_no_verificado"
    if not c.nuevo or c.nuevo==c.anterior:return "artefacto_no_cambiado"
    if (c.caso,c.nuevo)!=(r.caso,r.build) or not r.alcance_igual:return "retest_no_comparable"
    if not r.evidencia or not r.version_corregida or not r.runtime_verificado or not r.regresion:return "pendiente"
    return "cierre_propuesto"
def ejemplo():
    return Cambio("LAB-0001","B1","B2",True,"E1",True),Retest("LAB-0001","B2",True,True,True,True,"E2",T0)
def demo():return cerrar(*ejemplo(),T0)
if __name__=="__main__":print(demo())
