"""Comparación de configuración efectiva de fixtures, con tipos estrictos."""
from matriz import Estado
from dataclasses import dataclass


@dataclass(frozen=True)
class Regla:
    id: str
    campo: str
    esperado: bool | int | str


def revisar(reglas, observado):
    if len({r.id for r in reglas}) != len(reglas):
        raise ValueError("reglas duplicadas")
    salida = {}
    for r in reglas:
        if r.campo not in observado or observado[r.campo] is None:
            estado = Estado.INDETERMINADO
        else:
            v = observado[r.campo]
            estado = Estado.PASA if type(v) is type(r.esperado) and v == r.esperado else Estado.FALLA
        salida[r.id] = estado
    return salida


def ejemplo():
    reglas = [Regla("T1", "debug", False), Regla("T2", "max_sesiones", 10),
              Regla("T3", "registro", True)]
    return revisar(reglas, {"debug": False, "max_sesiones": "10"})


if __name__ == "__main__":
    print({k: v.value for k,v in ejemplo().items()})
