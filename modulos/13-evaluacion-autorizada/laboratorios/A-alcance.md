# Laboratorio A — Motor de alcance con denegación por defecto

[Índice](../README.md) · [Código](../codigo/alcance.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Representar autorización como predicado sobre actor, objeto, método e instante sin ejecutar acciones. La exclusión prevalece sobre permiso. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

Lee Solicitud y Alcance: dataclasses congeladas; permisos son tuplas exactas en frozenset. decidir primero verifica aprobación/suspensión, luego zona y ventana semiabierta, exclusión y permiso exacto. T0 es un instante de aula, no reloj real.

## 1. Reproducir

```bash
python3 -B codigo/alcance.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
[(True, 'permitido'), (False, 'exclusion'), (False, 'sin_permiso_exacto')]
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k AlcanceTest -v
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
from alcance import *
from dataclasses import replace
a = ejemplo()
s = Solicitud("evaluador-a", "portal-lab", Accion.PROBAR, T0)
assert a.decidir(s) == (True, "permitido")
assert a.decidir(replace(s, activo="prod-ficticia")) == (False, "exclusion")
assert not a.decidir(replace(s, instante=a.fin))[0]
assert not a.decidir(replace(s, actor="otro"))[0]
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

Observar tres decisiones: permitido, exclusión y sin permiso exacto. Probar una solicitud con la hora final y comprobar que se rechaza. Una autorización simbólica no habilita ningún activo real. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
