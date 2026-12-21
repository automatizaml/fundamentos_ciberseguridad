"""Política de aula explícita; no CVSS, SSVC ni riesgo probabilístico."""
from dataclasses import dataclass
from decimal import Decimal as D
@dataclass(frozen=True)
class Caso:
    id:str
    aplicabilidad:str
    impacto:str
    alcance:str
    kev:bool|None
    epss:D|None
    control_verificado:bool
    evidencia:str

def decidir(c):
    if c.aplicabilidad not in {"afectado","no_afectado","corregido","indeterminado"} or c.impacto not in {"alto","medio","bajo"} or c.alcance not in {"permitido","denegado","desconocido"}:raise ValueError("clasificación")
    if c.epss is not None and (not c.epss.is_finite() or not D(0)<=c.epss<=D(1)):raise ValueError("epss")
    if not c.evidencia or c.aplicabilidad=="indeterminado":return "VALIDAR"
    if c.aplicabilidad in {"no_afectado","corregido"}:return "REVISAR_CIERRE"
    if c.kev is True:return "P1" # no descender por control compensatorio
    if c.impacto=="alto" and c.alcance in {"permitido","desconocido"}:return "P1"
    if c.epss is not None and c.epss>=D(".2") and c.alcance!="denegado":return "P1"
    if c.impacto=="alto" or c.alcance!="denegado" or c.kev is None or c.epss is None or not c.control_verificado:return "P2"
    return "P3"
def ejemplo():
    return [Caso("LAB-0001","afectado","medio","denegado",True,D(".08"),True,"E1"),
            Caso("LAB-0002","afectado","alto","permitido",False,D(".02"),False,"E2"),
            Caso("LAB-0003","indeterminado","alto","desconocido",None,None,False,"E3"),
            Caso("LAB-0004","afectado","bajo","denegado",False,D(".01"),True,"E4")]
def demo():return {c.id:decidir(c) for c in ejemplo()}
if __name__=="__main__":print(demo())
