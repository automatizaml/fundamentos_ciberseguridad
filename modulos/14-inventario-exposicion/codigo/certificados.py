"""Metadatos de certificados sintéticos, no validación X.509 ni trust."""
from dataclasses import dataclass
from datetime import datetime,timezone,timedelta
from dns_fixture import normalizar
from observaciones import T0


@dataclass(frozen=True)
class Cert:
    id:str
    san:tuple[str,...]
    desde:datetime
    hasta:datetime
    evidencia:str


def revisar(c,nombre,corte,aviso_dias=30):
    if any(d.utcoffset() is None for d in (c.desde,c.hasta,corte)) or c.desde>=c.hasta or aviso_dias<0:
        raise ValueError("fechas inválidas")
    if not c.evidencia:return "sin_evidencia"
    # Solo SAN exactos .test. No comodines ni validación de cadena.
    if normalizar(nombre) not in {normalizar(n) for n in c.san}:return "nombre_no_inventariado"
    if corte<c.desde:return "aun_no_vigente"
    if corte>c.hasta:return "vencido"
    if c.hasta-corte<=timedelta(days=aviso_dias):return "renovacion_proxima"
    return "vigencia_metadata_ok"


def ejemplo():
    return Cert("C1",("portal.lab.test",),T0-timedelta(days=5),T0+timedelta(days=10),"E1")


def demo():
    c=ejemplo()
    return revisar(c,"portal.lab.test",T0),revisar(c,"api.lab.test",T0)


if __name__=="__main__":
    print(demo())
