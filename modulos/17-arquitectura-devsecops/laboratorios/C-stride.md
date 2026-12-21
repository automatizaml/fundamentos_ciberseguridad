# Laboratorio C — STRIDE: hipótesis de amenazas y propiedades

[Volver al módulo](../README.md) · [Teoría](../03-stride.md) · [Código](../codigo/stride.py)

## Objetivo, alcance y arquitectura

Vincular hipótesis de amenaza a objetivos existentes y requisitos. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

Amenaza contiene id, objetivo, categoría, propiedad y requisito. revisar detecta inconsistencias; resumen describe el conjunto.

## Demostración verificada

```bash
python3 -B codigo/stride.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'S': 1, 'T': 2, 'R': 2, 'I': 2, 'D': 1, 'E': 2}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from stride import *
from dataclasses import replace
assert revisar(AMENAZAS)==[]
assert sum(resumen(AMENAZAS).values())==10
assert revisar([replace(AMENAZAS[0],objetivo="otro")])==["T01"]
assert revisar([replace(AMENAZAS[0],categoria="X")])==["T01"]
print(resumen(AMENAZAS))
PY
```

Resultado observado:

```text
{'S': 1, 'T': 2, 'R': 2, 'I': 2, 'D': 1, 'E': 2}
```

Formula una hipótesis sobre un flujo ficticio que no esté en el DFD; primero describe el flujo, no atribuyas vulnerabilidad.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k STRIDE -v
```

Filtro equivalente en modo quiet: 6 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
