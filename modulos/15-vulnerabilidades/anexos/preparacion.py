"""Variables de aula, sin feeds ni datos reales."""
from decimal import Decimal as D
from dataclasses import replace
from datetime import timedelta
from functools import cmp_to_key
import limites as l, autorizacion as a, registros as r, versiones as v, debian as db
import sbom as sb, aplicabilidad as ap, vex as vx, cvss31 as c3, cvss40 as c4
import epss as e, senales as s, triage as tr, prioridad as p, remediacion as re, metricas as m, integrador as it
co,ad=ap.ejemplo()
va=vx.ejemplo()
sa,sr=sb.ejemplo()
eps,kev=s.ejemplo()
rows=e.ejemplo()
casos=p.ejemplo()
cambio,retest=re.ejemplo()
ctx=a.Contexto("U1","T1",frozenset({"lector_propio"}))
doc=a.Registro("D1","T1","U1")
