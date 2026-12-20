# Laboratorio O — Corte temporal y métricas de cartera

[Índice](../README.md) · [Código](../codigo/metricas.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Calcular vencimientos al corte e intervalo Wilson bajo supuestos Bernoulli. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

Ticket registra creado, vence y cerrado; resumen valida cronología y compara con corte. Wilson calcula centro y radio del intervalo con z normal; devuelve N/D si n=0. No mide riesgo ni eficacia global.

## 1. Reproducir

```bash
python3 -B codigo/metricas.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
((0, 0.11351339317396876), {'abiertos': 1, 'abiertos_vencidos': 1, 'cerrados': 0, 'cerrados_a_tiempo': 0, 'cumplimiento_cerrados': None})
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k MetricasTest -v
```

Evidencia de ejecución del filtro (modo -q):

```text
----------------------------------------------------------------------
Ran 7 tests in 0.000s

OK
```

## 3. Comprobación guiada

Ejecuta este bloque completo desde la carpeta del módulo, en shell POSIX. No requiere modificar el código.

```bash
PYTHONPATH=codigo python3 -B - <<'PYLAB'
from metricas import *
from alcance import T0
from datetime import timedelta
t=Ticket("H1",T0,T0+timedelta(hours=1),T0+timedelta(hours=3))
assert resumen([t],T0+timedelta(hours=2))["abiertos_vencidos"]==1
assert resumen([t],T0+timedelta(hours=4))["cumplimiento_cerrados"]==0
assert abs(wilson(0,30)[1]-.113513393)<1e-8
assert wilson(0,0) is None
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

0/30 da límite superior Wilson de aproximadamente .113513; un ticket abierto vencido, cero cierres (cumplimiento None). Cambia corte antes y después del cierre hipotético. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
