"""Decisión VEX de aula, sin firma ni validación CSAF/CycloneDX/OpenVEX."""
from dataclasses import dataclass
from datetime import datetime,timedelta,timezone
T0=datetime(2026,12,20,12,tzinfo=timezone.utc)
@dataclass(frozen=True)
class Vex:
    id:str
    build:str
    estado:str
    justificacion:str
    evidencia:str
    emisor:str
    revision:datetime
def revisar(v,id,build,corte,edad_max,emisores):
    if corte.utcoffset() is None or v.revision.utcoffset() is None or edad_max<timedelta(0):raise ValueError("tiempo")
    if v.id!=id or v.build!=build:return "no_aplica_a_identidad"
    if v.revision>corte:raise ValueError("futuro")
    if v.emisor not in emisores or not v.evidencia or corte-v.revision>edad_max:return "indeterminado"
    if v.estado not in {"afectado","no_afectado","corregido","investigando"}:raise ValueError("estado")
    if v.estado in {"no_afectado","corregido"} and not v.justificacion:return "indeterminado"
    return v.estado
def ejemplo():return Vex("LAB-0001","B1","no_afectado","componente no presente en artefacto","E1","proveedor-lab",T0)
def demo():
    v=ejemplo()
    return [revisar(v,"LAB-0001",b,T0,timedelta(days=7),{"proveedor-lab"}) for b in ("B1","B2")]
if __name__=="__main__":print(demo())
