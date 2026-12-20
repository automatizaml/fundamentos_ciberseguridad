# Laboratorio I — Examen tipado de configuración declarada/efectiva

[Índice](../README.md) · [Código](../codigo/configuracion.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Clasificar observaciones de configuración sin cambios al sistema. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

Regla expresa campo esperado con tipo y valor; revisar distingue ausencia/None, tipos no idénticos y valor. Un dict es snapshot de fixture, no lee proceso real.

## 1. Reproducir

```bash
python3 -B codigo/configuracion.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
{'T1': 'pasa', 'T2': 'falla', 'T3': 'indeterminado'}
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k ConfigTest -v
```

Evidencia de ejecución del filtro (modo -q):

```text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
```

## 3. Comprobación guiada

Ejecuta este bloque completo desde la carpeta del módulo, en shell POSIX. No requiere modificar el código.

```bash
PYTHONPATH=codigo python3 -B - <<'PYLAB'
from configuracion import *
r=[Regla("T1","debug",False)]
assert revisar(r,{"debug":False})["T1"]==Estado.PASA
assert revisar(r,{"debug":0})["T1"]==Estado.FALLA
assert revisar(r,{})["T1"]==Estado.INDETERMINADO
assert revisar(r,{"debug":None})["T1"]==Estado.INDETERMINADO
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

Demo: T1 pasa, T2 falla por tipo, T3 indeterminado. Cambia valor textual a entero y aporta registro. No confundir ausencia con default. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
