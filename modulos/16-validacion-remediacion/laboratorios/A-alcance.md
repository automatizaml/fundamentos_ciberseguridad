# Laboratorio A — Alcance

[Volver al módulo](../README.md) · [Teoría](../02-alcance.md) · [Código](../codigo/alcance.py)

## Objetivo, alcance y arquitectura

Comprobar el permiso simbólico y sus fronteras temporales. El objetivo fijo es portal-documental-lab; no se prueba un host. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

El modelo compara identidad de revisión, destino, operación y una ventana semiabierta con fechas conscientes de zona.

## Demostración verificada

```bash
python3 -B codigo/alcance.py
```

Salida obtenida (en integración se resume):

```text
{'en_ventana': True, 'fin_exclusivo': False, 'revision_distinta': False}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from alcance import *
from datetime import datetime,timedelta
t=datetime(2026,12,20,12,tzinfo=UTC)
a=Alcance(LAB,t,t+timedelta(hours=1),frozenset({"leer"}),True,"lab-v2")
assert verificar(a,LAB,"leer",t,"lab-v2")
assert not verificar(a,LAB,"leer",a.hasta,"lab-v2")
assert not verificar(a,LAB,"retest",t,"lab-v2")
assert not verificar(a,LAB,"leer",t,"otra")
print("inicio permitido; fin, operación y revisión denegados")
PY
```

Salida comprobada:

```text
inicio permitido; fin, operación y revisión denegados
```

Predice el resultado en el instante final y luego cambia la revisión. Una aprobación simbólica no es autorización de un sistema.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Alcance -v
```

El filtro equivalente en modo quiet ejecutó 9 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
