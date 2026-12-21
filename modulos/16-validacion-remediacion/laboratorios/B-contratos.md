# Laboratorio B — Contratos

[Volver al módulo](../README.md) · [Teoría](../03-oraculos.md) · [Código](../codigo/contratos.py)

## Objetivo, alcance y arquitectura

Medir una denegación incluyendo efectos secundarios y campos visibles. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

Contrato declara el oráculo; Resultado representa hechos observados. evaluar compara cada magnitud independientemente.

## Demostración verificada

```bash
python3 -B codigo/contratos.py
```

Salida obtenida (en integración se resume):

```text
[{'id': 'denegacion', 'veredicto': 'PASA', 'fallos': []}, {'id': 'denegacion', 'veredicto': 'FALLA', 'fallos': ['cambios']}, {'id': 'denegacion', 'veredicto': 'NO_EJECUTADO', 'fallos': ['sin resultado']}]
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from contratos import *
c=Contrato("C-1",404,0,1,frozenset({"error"}))
a=Resultado(404,0,1,frozenset({"error"}))
b=Resultado(404,1,0,frozenset({"error","titulo"}))
assert evaluar(c,a)["veredicto"]=="PASA"
assert evaluar(c,b)["fallos"]==["cambios","eventos","campos"]
assert evaluar(c,None)["veredicto"]=="NO_EJECUTADO"
print(evaluar(c,b))
PY
```

Salida comprobada:

```text
{'id': 'C-1', 'veredicto': 'FALLA', 'fallos': ['cambios', 'eventos', 'campos']}
```

Modifica solo la observación b; una salida 404 no garantiza estado intacto. Estos resultados son datos sintéticos, no salida de un sistema anterior.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Contratos -v
```

El filtro equivalente en modo quiet ejecutó 6 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
