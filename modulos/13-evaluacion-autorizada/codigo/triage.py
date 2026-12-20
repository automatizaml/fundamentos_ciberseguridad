"""Señales de detector, verdad etiquetada y deduplicación contextual."""
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Alerta:
    herramienta: str
    activo: str
    componente: str
    control: str
    build: str
    evidencia: str


def agrupar(alertas):
    grupos = {}
    for a in alertas:
        if not all((a.herramienta, a.activo, a.componente, a.control, a.build, a.evidencia)):
            raise ValueError("alerta incompleta")
        clave = (a.activo, a.componente, a.control, a.build)
        grupos.setdefault(clave, []).append(a)
    return grupos


def dividir(a, b):
    return Fraction(a, b) if b else None


def metricas(tp, fp, tn, fn):
    if any(type(n) is not int or n < 0 for n in (tp,fp,tn,fn)):
        raise ValueError("conteo inválido")
    return {"precision": dividir(tp, tp+fp), "sensibilidad": dividir(tp,tp+fn),
            "especificidad": dividir(tn,tn+fp), "prevalencia": dividir(tp+fn,tp+fp+tn+fn),
            "exactitud": dividir(tp+tn,tp+fp+tn+fn)}


def demo():
    # 10 positivos reales entre 1000; detector 90% sensibilidad, 90% especificidad.
    return {k: float(v) if v is not None else None for k,v in metricas(9,99,891,1).items()}


if __name__ == "__main__":
    print(demo())
