# Laboratorio B — Cambios de alcance con revisión esperada

[Índice](../README.md) · [Código](../codigo/cambios.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Simular una ampliación lógica de una ficha de autorización, sin tocar sistemas. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

proponer conserva revisión base y conjuntos inmutables. activar exige aprobación de propietario y seguridad, sesión vigente, coincidencia de revisión y exclusiones preservadas. replace crea objeto nuevo: el anterior no cambia. Los booleanos no autentican personas.

## 1. Reproducir

```bash
python3 -B codigo/cambios.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
(False, True, 2)
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k CambiosTest -v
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
from alcance import *
from cambios import *
a = ejemplo()
p = proponer(a, a.permisos | {("evaluador-a","api-lab",Accion.EXAMINAR)}, a.excluidos)
s = Solicitud("evaluador-a","api-lab",Accion.EXAMINAR,T0)
b = activar(a,p,propietario=True,seguridad=True)
assert not a.decidir(s)[0] and b.decidir(s)[0]
try:
    activar(b,p,propietario=True,seguridad=True)
except ValueError:
    pass
else:
    raise AssertionError("propuesta obsoleta aceptada")
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

Demo: (False, True, 2), permiso nuevo únicamente en revisión 2. Intenta activar propuesta antigua o sin segunda aprobación; debe fallar. No suavizar exclusiones por comodidad. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
