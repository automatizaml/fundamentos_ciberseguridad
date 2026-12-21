# Laboratorio O — SBOM, relación transitiva e inventario entregado

[Volver al módulo](../README.md) · [Teoría](../15-sbom.md) · [Código](../codigo/sbom.py)

## Objetivo, alcance y arquitectura

Conciliar inventario y dependencias indirectas, sin analizar artefactos de terceros. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

construir verifica nodos y aristas, recorre desde app y serializa componentes ordenados. conciliar compara estructura.

## Demostración verificada

```bash
python3 -B codigo/sbom.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'componentes': 2, 'integridad': True}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from sbom import *
from sca import LOCK
b=construir(LOCK,GRAFO)
assert [c["nombre"] for c in b["componentes"]]==["lab-parser","lab-util"]
assert conciliar(b,LOCK,GRAFO)
assert not conciliar({**b,"componentes":b["componentes"][:1]},LOCK,GRAFO)
try:construir(LOCK,{**GRAFO,"lab-util":()})
except ValueError:pass
else:raise AssertionError("componente desconectado")
print("dos componentes, indirecto incluido; inventario incompleto rechazado")
PY
```

Resultado observado:

```text
dos componentes, indirecto incluido; inventario incompleto rechazado
```

El JSON no es CycloneDX ni SPDX; la comparación no inspecciona paquetes instalados.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k SBOM -v
```

Filtro equivalente en modo quiet: 7 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
