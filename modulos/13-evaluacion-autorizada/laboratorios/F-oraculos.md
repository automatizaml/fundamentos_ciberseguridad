# Laboratorio F — Oráculo con efecto lateral y error de entorno

[Índice](../README.md) · [Código](../codigo/oraculos.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Decidir estado por expectativa y delta, no únicamente por código HTTP. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

Observacion reúne precondiciones y efecto. evaluar devuelve indeterminado si transporte, fixture, observación o evidencia faltan; compara estados del perfil y delta. El modelo no autentica origen de los valores y no hace peticiones.

## 1. Reproducir

```bash
python3 -B codigo/oraculos.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
['pasa', 'falla', 'indeterminado']
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k OraculosTest -v
```

Evidencia de ejecución del filtro (modo -q):

```text
----------------------------------------------------------------------
Ran 10 tests in 0.000s

OK
```

## 3. Comprobación guiada

Ejecuta este bloque completo desde la carpeta del módulo, en shell POSIX. No requiere modificar el código.

```bash
PYTHONPATH=codigo python3 -B - <<'PYLAB'
from oraculos import *
from dataclasses import replace
o=Observacion(True,True,403,2,2,True)
assert evaluar(o,False,0)==Estado.PASA
assert evaluar(replace(o,contador_despues=3),False,0)==Estado.FALLA
assert evaluar(replace(o,estado_http=503),False,0)==Estado.INDETERMINADO
assert evaluar(replace(o,contador_antes=None),False,0)==Estado.INDETERMINADO
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

Demo: pasa, falla, indeterminado. Cambia contador después de una denegación y observa la falla; si se desconoce contador, no aprobar. Una API real puede requerir un código distinto, definido antes. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
