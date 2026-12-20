"""Matriz de trazabilidad y estados; cobertura no es eficacia."""
from dataclasses import dataclass
from enum import Enum
from collections import Counter


class Estado(str, Enum):
    PENDIENTE = "pendiente"
    PASA = "pasa"
    FALLA = "falla"
    INDETERMINADO = "indeterminado"
    BLOQUEADO = "bloqueado"
    NO_APLICA = "no_aplica"


@dataclass(frozen=True)
class Caso:
    id: str
    control: str
    activo: str
    peso: int
    aplicable: bool = True


@dataclass(frozen=True)
class Resultado:
    id: str
    estado: Estado
    build: str
    evidencia: str = ""


def resumir(casos, resultados, build):
    por_id = {c.id: c for c in casos}
    if len(por_id) != len(casos) or any(type(c.peso) is not int or c.peso <= 0 for c in casos):
        raise ValueError("matriz inválida")
    if len({r.id for r in resultados}) != len(resultados):
        raise ValueError("resultado duplicado")
    if any(r.id not in por_id or not isinstance(r.estado, Estado) or not r.build for r in resultados):
        raise ValueError("resultado ajeno")
    rr = {r.id: r for r in resultados}
    estados, peso_total, peso_concluyente = Counter(), 0, 0
    for c in casos:
        r = rr.get(c.id)
        if not c.aplicable:
            if r and r.estado != Estado.NO_APLICA:
                raise ValueError("caso no aplicable ejecutado")
            estados[Estado.NO_APLICA.value] += 1
            continue
        peso_total += c.peso
        if r is None or r.build != build:
            estado = Estado.PENDIENTE
        else:
            estado = r.estado
            if estado == Estado.NO_APLICA:
                raise ValueError("no aplica requiere decisión previa")
            if estado in (Estado.PASA, Estado.FALLA) and not r.evidencia:
                raise ValueError("conclusión sin evidencia")
        estados[estado.value] += 1
        if estado in (Estado.PASA, Estado.FALLA):
            peso_concluyente += c.peso
    total = len(casos) - estados["no_aplica"]
    concl = estados["pasa"] + estados["falla"]
    return {"estados": dict(estados), "aplicables": total, "concluyentes": concl,
            "cobertura": concl / total if total else None,
            "ponderada": peso_concluyente / peso_total if peso_total else None,
            "tasa_pasa": estados["pasa"] / concl if concl else None}


def demo():
    casos = [Caso("T1", "C1", "portal", 3), Caso("T2", "C2", "portal", 1),
             Caso("T3", "C2", "bd", 2), Caso("T4", "C3", "bd", 1, False)]
    resultados = [Resultado("T1", Estado.PASA, "b2", "E1"),
                  Resultado("T2", Estado.FALLA, "b2", "E2"),
                  Resultado("T3", Estado.PASA, "b1", "E3")]
    return resumir(casos, resultados, "b2")


if __name__ == "__main__":
    print(demo())
