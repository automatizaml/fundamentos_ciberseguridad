"""Evaluar expectativa y efecto; distinguir fallo de infraestructura."""
from dataclasses import dataclass
from matriz import Estado


@dataclass(frozen=True)
class Observacion:
    transporte_ok: bool
    identidad_fixture_ok: bool
    estado_http: int | None
    contador_antes: int | None
    contador_despues: int | None
    evidencia: bool


def evaluar(o: Observacion, permitido: bool, mutacion: int):
    if type(mutacion) is not int or mutacion < 0 or (not permitido and mutacion != 0):
        raise ValueError("oráculo inválido")
    if not o.transporte_ok or not o.identidad_fixture_ok or not o.evidencia:
        return Estado.INDETERMINADO
    if o.estado_http is None or 500 <= o.estado_http <= 599:
        return Estado.INDETERMINADO
    if o.contador_antes is None or o.contador_despues is None:
        return Estado.INDETERMINADO
    estados = {200, 201} if permitido else {403}
    delta = o.contador_despues - o.contador_antes
    return Estado.PASA if o.estado_http in estados and delta == mutacion else Estado.FALLA


def demo():
    return [evaluar(Observacion(True, True, codigo, 2, despues, True), False, 0).value
            for codigo, despues in [(403, 2), (403, 3), (503, 2)]]


if __name__ == "__main__":
    print(demo())
