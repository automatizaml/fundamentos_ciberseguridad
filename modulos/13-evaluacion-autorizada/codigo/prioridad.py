"""Regla local de tratamiento; no calcula CVSS ni predice explotación."""
from dataclasses import dataclass
from datetime import date
import math


@dataclass(frozen=True)
class Contexto:
    confirmado: bool
    esencial: bool
    exposicion: str
    impacto: int
    control_verificado: bool
    kev: bool | None = None
    epss: float | None = None
    fecha_epss: date | None = None
    cvss: float | None = None


def priorizar(c, hoy):
    if c.exposicion not in {"externa", "interna", "aislada", "desconocida"} or type(c.impacto) is not int or not 1 <= c.impacto <= 4:
        raise ValueError("contexto inválido")
    if c.cvss is not None and not (math.isfinite(c.cvss) and 0 <= c.cvss <= 10):
        raise ValueError("CVSS inválido")
    if (c.epss is None) != (c.fecha_epss is None) or (c.epss is not None and
            (not math.isfinite(c.epss) or not 0 <= c.epss <= 1 or c.fecha_epss > hoy)):
        raise ValueError("EPSS inválido")
    vigente = c.epss is not None and (hoy-c.fecha_epss).days <= 7
    # No reemplaza evaluación contextual. KEV False != ausencia de amenaza.
    razones = ["EPSS_vigente" if vigente else "EPSS_no_disponible_o_vencido"]
    urgente = c.esencial and c.impacto == 4 and c.exposicion in {"externa", "desconocida"}
    amenaza = c.kev is True or (vigente and c.epss >= .1)
    if not c.confirmado:
        return ("VALIDAR_URGENTE" if urgente or amenaza else "VALIDAR"), razones
    if urgente or (c.kev is True and c.exposicion != "aislada"):
        return "P0", razones + ["contexto_critico"]
    if c.impacto >= 3 or amenaza or not c.control_verificado or c.exposicion in {"externa", "desconocida"}:
        return "P1", razones + ["riesgo_o_incertidumbre"]
    return "P2", razones + ["seguimiento"]


def demo():
    hoy = date(2026,12,20)
    return [priorizar(Contexto(ok,True,"externa",4,False),hoy)[0] for ok in (True,False)]


if __name__ == "__main__":
    print(demo())
