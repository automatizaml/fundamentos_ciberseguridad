# Laboratorio D — Matriz de cobertura, estados y builds

[Índice](../README.md) · [Código](../codigo/matriz.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Cuantificar cobertura y resultado sin ocultar casos pendientes. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

Caso fija control, activo, peso y aplicabilidad; Resultado liga estado, build y evidencia. resumir valida duplicados y correspondencia, ignora como obsoleto resultado de otra build, no cuenta no aplicables y divide solo si denominador no nulo.

## 1. Reproducir

```bash
python3 -B codigo/matriz.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
{'estados': {'pasa': 1, 'falla': 1, 'pendiente': 1, 'no_aplica': 1}, 'aplicables': 3, 'concluyentes': 2, 'cobertura': 0.6666666666666666, 'ponderada': 0.6666666666666666, 'tasa_pasa': 0.5}
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k MatrizTest -v
```

Evidencia de ejecución del filtro (modo -q):

```text
----------------------------------------------------------------------
Ran 12 tests in 0.000s

OK
```

## 3. Comprobación guiada

Ejecuta este bloque completo desde la carpeta del módulo, en shell POSIX. No requiere modificar el código.

```bash
PYTHONPATH=codigo python3 -B - <<'PYLAB'
from matriz import *
r=demo()
assert r["aplicables"]==3 and r["concluyentes"]==2
assert abs(r["cobertura"]-2/3)<1e-12
assert r["tasa_pasa"]==.5
try:
    resumir([Caso("T1","C1","A1",1)],[Resultado("T1",Estado.PASA,"B1")],"B1")
except ValueError:
    pass
else:
    raise AssertionError("sin evidencia")
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

Tres casos aplicables, dos concluyentes; cobertura 2/3, aprobación 1/2; ponderación 4/6. Prueba resultado concluyente sin evidencia y registra rechazo. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
