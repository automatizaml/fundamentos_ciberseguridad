"""Preflight, cuota, ventana y parada enclavada (reloj inyectado)."""
from dataclasses import dataclass
from threading import Lock
import math


@dataclass(frozen=True)
class Limites:
    max_acciones: int
    max_paralelas: int
    latencia_max_ms: float
    inicio: float
    fin: float


class Guardia:
    def __init__(self, limites):
        l = limites
        if (l.max_acciones < 1 or l.max_paralelas < 1 or l.latencia_max_ms <= 0
                or not all(math.isfinite(x) for x in (l.inicio, l.fin, l.latencia_max_ms))
                or l.inicio >= l.fin):
            raise ValueError("límites inválidos")
        self.l = l
        self.lock = Lock()
        self.usadas = 0
        self.activas = 0
        self.parada = None
        self.ultima_hora = l.inicio

    def reservar(self, ahora, *, alcance_ok, latencia_ms, salud_ok):
        with self.lock:
            if self.parada:
                return False, self.parada
            if not math.isfinite(ahora) or ahora < self.ultima_hora:
                self.parada = "reloj"
            elif not alcance_ok or not salud_ok:
                self.parada = "seguridad"
            elif not math.isfinite(latencia_ms) or not 0 <= latencia_ms <= self.l.latencia_max_ms:
                self.parada = "latencia"
            elif not self.l.inicio <= ahora < self.l.fin:
                self.parada = "ventana"
            elif self.usadas >= self.l.max_acciones:
                self.parada = "cuota"
            if self.parada:
                return False, self.parada
            self.ultima_hora = ahora
            if self.activas >= self.l.max_paralelas:
                return False, "concurrencia"
            self.usadas += 1
            self.activas += 1
            return True, "reservada"

    def liberar(self):
        with self.lock:
            if self.activas < 1:
                raise ValueError("sin reserva")
            self.activas -= 1


def demo():
    g = Guardia(Limites(3, 1, 100, 0, 10))
    r = [g.reservar(1, alcance_ok=True, latencia_ms=10, salud_ok=True)]
    g.liberar()
    r.append(g.reservar(2, alcance_ok=True, latencia_ms=300, salud_ok=True))
    r.append(g.reservar(3, alcance_ok=True, latencia_ms=10, salud_ok=True))
    return r


if __name__ == "__main__":
    print(demo())
