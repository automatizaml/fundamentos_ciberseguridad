# Laboratorio N — Ciclo de hallazgo y retest independiente

[Índice](../README.md) · [Código](../codigo/flujo.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Conservar historial del hallazgo y exigir retest de misma build/control con base y denegación. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

Hallazgo inmutable guarda IDs, build, fase y eventos; confirmar y declarar validan transición; retest diferencia resultado incompleto, fallo o cierre. Identidades sintéticas, no autenticación ni gestión de riesgo real.

## 1. Reproducir

```bash
python3 -B codigo/flujo.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
('cerrado', 3)
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k FlujoTest -v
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
from flujo import *
h=declarar(confirmar(Hallazgo("H1","B1"),"E1"),"B2","dev-a")
p=dict(build="B2",evaluador="eval-b",evidencia="E2",mismo_control=True,base_pasa=True,denegacion_pasa=True)
assert retest(h,**p).fase==Fase.CERRADO
assert retest(h,**dict(p,base_pasa=False)).fase==Fase.REABIERTO
assert retest(h,**dict(p,base_pasa=None)).fase==Fase.CORREGIDO_DECLARADO
try:
    retest(h,**dict(p,evaluador="dev-a"))
except PermissionError:
    pass
else:
    raise AssertionError("sin independencia")
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

Demo ('cerrado',3). Simula regreso del problema, inconcluso y evaluador que hizo corrección. La última situación debe lanzar PermissionError; una regresión reabre. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
