# Laboratorio A — Arquitectura web y diagramas de flujo de datos

[Volver al módulo](../README.md) · [Teoría](../01-dfd.md) · [Código](../codigo/dfd.py)

## Objetivo, alcance y arquitectura

Validar el inventario de nodos y flujos, y localizar fronteras de confianza. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

Un Nodo identifica zona y tipo; Flujo declara iniciador, destino, dato y canal lógico. cruces requiere un DFD válido.

## Demostración verificada

```bash
python3 -B codigo/dfd.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'nodos': 11, 'flujos': 10, 'cruces': ('F01', 'F02', 'F04', 'F05', 'F06', 'F07', 'F08', 'F09', 'F10')}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from dfd import *
from dataclasses import replace
assert validar(NODOS,FLUJOS)==[]
assert len(cruces(NODOS,FLUJOS))==9
assert "F03" not in cruces(NODOS,FLUJOS)
assert "flujo:F01" in validar(NODOS,(replace(FLUJOS[0],destino="otro"),))
print("11 nodos, 10 flujos, 9 cruces; referencia ajena rechazada")
PY
```

Resultado observado:

```text
11 nodos, 10 flujos, 9 cruces; referencia ajena rechazada
```

Explica por qué F03 no cruza zona, pero sigue siendo una frontera de proceso. El grafo es conceptual: no inventario efectivo.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k DFD -v
```

Filtro equivalente en modo quiet: 8 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
