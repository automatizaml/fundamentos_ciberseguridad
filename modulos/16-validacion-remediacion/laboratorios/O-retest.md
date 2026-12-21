# Laboratorio O — Retest

[Volver al módulo](../README.md) · [Teoría](../16-retest.md) · [Código](../codigo/retest.py)

## Objetivo, alcance y arquitectura

Practicar las transiciones de un expediente con baseline simulado. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

resolver compara caso, contrato, fixture, ámbito y revisiones; la procedencia determina si solo es demostración.

## Demostración verificada

```bash
python3 -B codigo/retest.py
```

Salida obtenida (en integración se resume):

```text
{"['PASA']": 'DEMOSTRACION', "['FALLA']": 'REGRESION', "['BLOQUEADO']": 'PENDIENTE', '[]': 'PENDIENTE'}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from retest import *
a=dict(caso="C-1",contrato="R-01",fixture="F-1",alcance="lab",revision="v1",resultado="FALLA",procedencia="simulado")
b={**a,"revision":"v2","resultado":"PASA","procedencia":"observado"}
assert resolver(a,b,"v1","v2",["PASA"])=="DEMOSTRACION"
assert resolver(a,b,"v1","v2",["FALLA"])=="REGRESION"
assert resolver(a,b,"v1","v2",["NO_EJECUTADO"])=="PENDIENTE"
assert resolver(a,{**b,"fixture":"F-2"},"v1","v2",["PASA"])=="NO_COMPARABLE"
print("demostración, regresión, pendiente, no comparable")
PY
```

Salida comprobada:

```text
demostración, regresión, pendiente, no comparable
```

No cambies procedencia a observado sin evidencia. Un historial hipotético no acredita una vulnerabilidad real.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Retest -v
```

El filtro equivalente en modo quiet ejecutó 8 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
