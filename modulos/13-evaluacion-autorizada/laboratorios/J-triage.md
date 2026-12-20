# Laboratorio J — Triage, tasa base y deduplicación

[Índice](../README.md) · [Código](../codigo/triage.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Medir detector sobre verdad sintética y agrupar señales conservando observaciones. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

metricas calcula cocientes exactos con Fraction y None para denominador cero. agrupar usa tupla activo, componente, control, build; no fusiona builds. Los metadatos son ficticios; no se conecta a fuentes de CVE.

## 1. Reproducir

```bash
python3 -B codigo/triage.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
{'precision': 0.08333333333333333, 'sensibilidad': 0.9, 'especificidad': 0.9, 'prevalencia': 0.01, 'exactitud': 0.9}
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k TriageTest -v
```

Evidencia de ejecución del filtro (modo -q):

```text
----------------------------------------------------------------------
Ran 8 tests in 0.000s

OK
```

## 3. Comprobación guiada

Ejecuta este bloque completo desde la carpeta del módulo, en shell POSIX. No requiere modificar el código.

```bash
PYTHONPATH=codigo python3 -B - <<'PYLAB'
from triage import *
from dataclasses import replace
from fractions import Fraction
a=Alerta("HERRA","A1","COMP","C1","B1","E1")
assert metricas(9,99,891,1)["precision"]==Fraction(1,12)
assert metricas(0,0,100,0)["precision"] is None
assert len(agrupar([a,replace(a,evidencia="E2",herramienta="HERRB")]))==1
assert len(agrupar([a,replace(a,build="B2")]))==2
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

Precisión 1/12, sensibilidad y especificidad 90%, exactitud 90% en 1000 etiquetas. Duplica señal por distinta herramienta manteniendo evidencia, observa un grupo; otra build genera otro grupo. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
