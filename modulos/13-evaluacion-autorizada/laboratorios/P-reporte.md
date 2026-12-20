# Laboratorio P — Exportación reproducible de hallazgos

[Índice](../README.md) · [Código](../codigo/reporte.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Exportar campos cerrados no sensibles a JSON y CSV en memoria. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

Fila fija IDs, estado y prioridad; validar rechaza IDs fuera de perfil y duplicados, registros ordena; exportar usa csv.DictWriter y JSON. No sanitiza texto arbitrario ni convierte una salida de herramienta en hallazgo.

## 1. Reproducir

```bash
python3 -B codigo/reporte.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
[{"build":"B1","caso":"T2","estado":"falla","evidencia":"E1","id":"H1","prioridad":"P1"}]
id,caso,build,estado,evidencia,prioridad
H1,T2,B1,falla,E1,P1
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k ReporteTest -v
```

Evidencia de ejecución del filtro (modo -q):

```text
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

## 3. Comprobación guiada

Ejecuta este bloque completo desde la carpeta del módulo, en shell POSIX. No requiere modificar el código.

```bash
PYTHONPATH=codigo python3 -B - <<'PYLAB'
from reporte import *
from dataclasses import replace
f=Fila("H1","T1","B1",Estado.FALLA,"E1","P1")
a,b=exportar([f])
assert json.loads(a)==list(csv.DictReader(io.StringIO(b)))
try:
    exportar([replace(f,id="=1+1")])
except ValueError:
    pass
else:
    raise AssertionError("campo fuera de perfil")
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

JSON y CSV representan mismos registros, y el orden de entrada no altera bytes. Intento de ID con sintaxis de fórmula debe rechazarse. No exporta datos personales. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
