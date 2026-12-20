"""Proveniencia, vigencia y contradicción explícita de evidencias."""
from dataclasses import dataclass
from datetime import datetime, timezone, timedelta
from enum import Enum

T0=datetime(2026,12,20,12,tzinfo=timezone.utc)


class Estado(str,Enum):
    CONOCIDO="conocido"
    CONFLICTO="conflicto"
    VENCIDO="vencido"
    DESCONOCIDO="desconocido"


@dataclass(frozen=True)
class Observacion:
    activo: str
    campo: str
    valor: str
    fuente: str
    hora: datetime
    evidencia: str


def reconciliar(obs,activo,campo,corte,max_edad):
    if corte.utcoffset() is None or max_edad<timedelta(0):
        raise ValueError("corte/edad")
    filas=[o for o in obs if (o.activo,o.campo)==(activo,campo)]
    if any(o.hora.utcoffset() is None or o.hora>corte or not o.fuente or not o.evidencia or not isinstance(o.valor,str) for o in filas):
        raise ValueError("observación inválida")
    vigentes=[o for o in filas if corte-o.hora<=max_edad]
    if not vigentes:
        return (Estado.VENCIDO if filas else Estado.DESCONOCIDO),None,()
    # Última observación por fuente; dos valores simultáneos de la misma fuente
    # siguen siendo conflicto. No declarar ganador por cantidad de informes.
    ult={f:max(o.hora for o in vigentes if o.fuente==f) for f in {o.fuente for o in vigentes}}
    vigentes=[o for o in vigentes if o.hora==ult[o.fuente]]
    valores={o.valor for o in vigentes}
    refs=tuple(sorted(o.evidencia for o in vigentes))
    return (Estado.CONOCIDO,next(iter(valores)),refs) if len(valores)==1 else (Estado.CONFLICTO,None,refs)


def ejemplo():
    return [Observacion("VM1","build","B1","inventario",T0,"E1"),
            Observacion("VM1","build","B2","runtime",T0,"E2")]


def demo():
    return reconciliar(ejemplo(),"VM1","build",T0,timedelta(hours=1))


if __name__=="__main__":
    print(demo())
