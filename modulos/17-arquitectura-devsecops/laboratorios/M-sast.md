# Laboratorio M — SAST: análisis estático, oráculos y límites de inferencia

[Volver al módulo](../README.md) · [Teoría](../13-sast.md) · [Código](../codigo/sast.py)

## Objetivo, alcance y arquitectura

Usar AST real para comprobar reglas puntuales sobre fuentes inocuas de aula. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

analizar parsea texto acotado y detecta nodos Call/Import específicos sin ejecutarlo.

## Demostración verificada

```bash
python3 -B codigo/sast.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'fuente': [], 'control': [{'regla': 'LLAMADA', 'linea': 1}]}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from sast import *
assert analizar(FUENTE)==[]
assert analizar("breakpoint()")==[{"regla":"LLAMADA","linea":1}]
assert analizar("x='breakpoint()'")==[]
assert analizar("import socket")==[{"regla":"IMPORT","linea":1}]
assert analizar("def foo(")==[{"regla":"SINTAXIS","linea":0}]
print("AST distingue llamada de literal y detecta sintaxis inválida")
PY
```

Resultado observado:

```text
AST distingue llamada de literal y detecta sintaxis inválida
```

No ejecutar fuentes de control negativo. No es sandbox ni SAST completo; identifica falsos negativos posibles a nivel conceptual.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k SAST -v
```

Filtro equivalente en modo quiet: 8 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
