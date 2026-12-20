"""Revisiones del alcance: aprobación explícita, no ampliación automática."""
from dataclasses import dataclass, replace
from alcance import Alcance, ejemplo, Solicitud, Accion, T0


@dataclass(frozen=True)
class Propuesta:
    anterior: int
    permisos: frozenset
    excluidos: frozenset


def proponer(actual: Alcance, permisos, excluidos):
    return Propuesta(actual.revision, frozenset(permisos), frozenset(excluidos))


def activar(actual: Alcance, p: Propuesta, *, propietario: bool, seguridad: bool):
    # Booleanos de aula: no autentican a ningún firmante.
    if p.anterior != actual.revision:
        raise ValueError("propuesta obsoleta")
    if propietario is not True or seguridad is not True or actual.suspendido or not actual.aprobado:
        raise PermissionError("no aprobada")
    # Las exclusiones de esta sesión son irreversibles por diseño.
    if not actual.excluidos <= p.excluidos:
        raise PermissionError("exclusiones no relajables")
    return replace(actual, revision=actual.revision + 1,
                   permisos=p.permisos, excluidos=p.excluidos)


def demo():
    actual = ejemplo()
    s = Solicitud("evaluador-a", "api-lab", Accion.EXAMINAR, T0)
    p = proponer(actual, actual.permisos | {(s.actor, s.activo, s.accion)}, actual.excluidos)
    nuevo = activar(actual, p, propietario=True, seguridad=True)
    return actual.decidir(s)[0], nuevo.decidir(s)[0], nuevo.revision


if __name__ == "__main__":
    print(demo())
