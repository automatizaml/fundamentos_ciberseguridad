# Laboratorio E — Muestreo hipergeométrico exacto

[Índice](../README.md) · [Código](../codigo/muestreo.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Calcular tamaño de muestra para detectar un mínimo de defectos hipotéticos con probabilidad de omisión acotada. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

prob_omitir calcula cociente de combinaciones como Fraction; n_minimo usa monotonía y bisección; muestra ordena el marco y el resultado, usa PRNG reproducible solo de aula.

## 1. Reproducir

```bash
python3 -B codigo/muestreo.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
(45, 0.0462063433620871, ['A2', 'A4'])
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k MuestreoTest -v
```

Evidencia de ejecución del filtro (modo -q):

```text
----------------------------------------------------------------------
Ran 9 tests in 0.000s

OK
```

## 3. Comprobación guiada

Ejecuta este bloque completo desde la carpeta del módulo, en shell POSIX. No requiere modificar el código.

```bash
PYTHONPATH=codigo python3 -B - <<'PYLAB'
from muestreo import *
from fractions import Fraction as F
n=n_minimo(100,5,F(1,20))
assert n==45
assert prob_omitir(100,5,n)<=F(1,20)<prob_omitir(100,5,n-1)
assert n_minimo(100,1,F(1,20))==95
assert prob_omitir(10,1,3)==F(7,10)
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

Para N=100,D=5,alfa=.05, mínimo 45 y omisión aproximada .046206. Para D=1 se necesita 95. Cambia a 10 defectos y compara; no infieras probabilidad posterior. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
