"""Motor de decisión de alcance simbólico; jamás realiza conexiones."""
from dataclasses import dataclass
from datetime import datetime, timezone, timedelta
from enum import Enum

UTC = timezone.utc
T0 = datetime(2026, 12, 20, 12, tzinfo=UTC)


class Accion(str, Enum):
    EXAMINAR = "examinar"
    ENTREVISTAR = "entrevistar"
    PROBAR = "probar"


@dataclass(frozen=True)
class Solicitud:
    actor: str
    activo: str
    accion: Accion
    instante: datetime


@dataclass(frozen=True)
class Alcance:
    revision: int
    inicio: datetime
    fin: datetime
    permisos: frozenset[tuple[str, str, Accion]]
    excluidos: frozenset[str]
    aprobado: bool
    suspendido: bool = False

    def __post_init__(self):
        if (self.revision < 1 or self.inicio.utcoffset() is None
                or self.fin.utcoffset() is None or self.fin <= self.inicio):
            raise ValueError("revisión o ventana inválida")

    def decidir(self, s: Solicitud):
        if self.suspendido or not self.aprobado:
            return False, "sin_vigencia"
        if s.instante.utcoffset() is None:
            return False, "hora_sin_zona"
        if not self.inicio <= s.instante < self.fin:
            return False, "fuera_ventana"
        if s.activo in self.excluidos:
            return False, "exclusion"
        if (s.actor, s.activo, s.accion) not in self.permisos:
            return False, "sin_permiso_exacto"
        return True, "permitido"


def ejemplo():
    return Alcance(1, T0, T0 + timedelta(hours=2),
                   frozenset({("evaluador-a", "portal-lab", Accion.EXAMINAR),
                              ("evaluador-a", "portal-lab", Accion.PROBAR),
                              ("evaluador-a", "prod-ficticia", Accion.PROBAR)}),
                   frozenset({"prod-ficticia"}), True)


def demo():
    a = ejemplo()
    return [a.decidir(Solicitud("evaluador-a", activo, Accion.PROBAR, T0))
            for activo in ("portal-lab", "prod-ficticia", "tercero")]


if __name__ == "__main__":
    print(demo())
