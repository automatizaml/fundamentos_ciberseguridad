"""Historial de hallazgos y aprobación de retest (modelo en memoria)."""
from dataclasses import dataclass, replace
from enum import Enum


class Fase(str, Enum):
    CANDIDATO = "candidato"
    CONFIRMADO = "confirmado"
    CORREGIDO_DECLARADO = "corregido_declarado"
    CERRADO = "cerrado"
    REABIERTO = "reabierto"


@dataclass(frozen=True)
class Hallazgo:
    id: str
    build: str
    fase: Fase = Fase.CANDIDATO
    eventos: tuple = ()


def confirmar(h, evidencia):
    if h.fase != Fase.CANDIDATO or not evidencia:
        raise ValueError("confirmación inválida")
    return replace(h, fase=Fase.CONFIRMADO, eventos=h.eventos+(("confirma", evidencia),))


def declarar(h, build, autor):
    if h.fase not in {Fase.CONFIRMADO, Fase.REABIERTO} or not build or build == h.build or not autor:
        raise ValueError("declaración inválida")
    return replace(h, fase=Fase.CORREGIDO_DECLARADO, build=build,
                   eventos=h.eventos+(("declara", autor, build),))


def retest(h, *, build, evaluador, evidencia, mismo_control, base_pasa, denegacion_pasa):
    if h.fase != Fase.CORREGIDO_DECLARADO or build != h.build or not evidencia or not evaluador:
        raise ValueError("retest sin correspondencia")
    if evaluador == h.eventos[-1][1]:
        raise PermissionError("revisión independiente requerida")
    if not mismo_control or base_pasa is None or denegacion_pasa is None:
        return h  # Inconcluso: no cierre.
    if type(base_pasa) is not bool or type(denegacion_pasa) is not bool:
        raise ValueError("resultado inválido")
    fase = Fase.CERRADO if base_pasa and denegacion_pasa else Fase.REABIERTO
    return replace(h, fase=fase, eventos=h.eventos+(("retest", evidencia, evaluador, build, fase.value),))


def demo():
    h = confirmar(Hallazgo("H1", "B1"), "E1")
    h = declarar(h, "B2", "dev-a")
    h = retest(h, build="B2", evaluador="eval-b", evidencia="E2", mismo_control=True,
               base_pasa=True, denegacion_pasa=True)
    return h.fase.value, len(h.eventos)


if __name__ == "__main__":
    print(demo())
