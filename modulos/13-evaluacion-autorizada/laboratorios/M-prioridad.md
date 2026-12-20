# Laboratorio M — Prioridad contextual, amenaza y vigencia

[Índice](../README.md) · [Código](../codigo/prioridad.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Separar severidad suministrada, datos de amenaza sintéticos y orden de tratamiento local. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

Contexto tiene campos de aplicación; priorizar valida valores y fecha, calcula EPSS vigente según umbral de aula, trata candidatos de forma separada, aplica condiciones P0–P2. No calcula CVSS ni consulta datos en línea.

## 1. Reproducir

```bash
python3 -B codigo/prioridad.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
['P0', 'VALIDAR_URGENTE']
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k PrioridadTest -v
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
from prioridad import *
from dataclasses import replace
from datetime import timedelta
h=date(2026,12,20)
c=Contexto(True,False,"interna",1,True)
assert priorizar(c,h)[0]=="P2"
assert priorizar(replace(c,kev=True),h)[0]=="P0"
assert priorizar(replace(c,confirmado=False,kev=True),h)[0]=="VALIDAR_URGENTE"
assert priorizar(replace(c,epss=.8,fecha_epss=h-timedelta(days=8)),h)[0]=="P2"
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

Demo ['P0','VALIDAR_URGENTE']. Cambia EPSS a vencido y comprueba que no se usa como vigente; compara candidato y confirmado. No confundir política de ejemplo con SLA universal. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
