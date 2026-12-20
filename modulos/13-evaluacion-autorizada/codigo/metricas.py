"""Métricas de gestión, tiempos explícitos y ventana de observación."""
from dataclasses import dataclass
from datetime import datetime
from math import sqrt, isfinite


def wilson(x, n, z=1.959963984540054):
    if type(x) is not int or type(n) is not int or not 0 <= x <= n or not isfinite(z) or z <= 0:
        raise ValueError("parámetro inválido")
    if n == 0:
        return None
    p = x/n
    c = (p+z*z/(2*n))/(1+z*z/n)
    d = z*sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return max(0,c-d), min(1,c+d)


@dataclass(frozen=True)
class Ticket:
    id: str
    creado: datetime
    vence: datetime
    cerrado: datetime | None = None


def resumen(tickets, corte):
    if corte.utcoffset() is None or len({t.id for t in tickets}) != len(tickets):
        raise ValueError("corte/IDs inválidos")
    vencidos, abiertos, cerrados, a_tiempo = 0, 0, 0, 0
    for t in tickets:
        tiempos = [t.creado, t.vence] + ([t.cerrado] if t.cerrado is not None else [])
        if any(d.utcoffset() is None for d in tiempos) or t.vence < t.creado or (t.cerrado is not None and t.cerrado < t.creado):
            raise ValueError("cronología inválida")
        if t.creado > corte:
            continue
        if t.cerrado is None or t.cerrado > corte:
            abiertos += 1
            vencidos += t.vence < corte
        else:
            cerrados += 1
            a_tiempo += t.cerrado <= t.vence
    return {"abiertos": abiertos, "abiertos_vencidos": vencidos, "cerrados": cerrados,
            "cerrados_a_tiempo": a_tiempo,
            "cumplimiento_cerrados": a_tiempo/cerrados if cerrados else None}


def demo():
    from alcance import T0
    from datetime import timedelta
    return wilson(0, 30), resumen([Ticket("H1",T0,T0+timedelta(hours=1))],T0+timedelta(hours=2))


if __name__ == "__main__":
    print(demo())
