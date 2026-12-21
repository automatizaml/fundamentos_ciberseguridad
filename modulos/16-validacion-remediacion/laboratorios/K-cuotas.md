# Laboratorio K — Cuotas

[Volver al módulo](../README.md) · [Teoría](../12-presupuesto.md) · [Código](../codigo/cuotas.py)

## Objetivo, alcance y arquitectura

Verificar saldo de una ventana lógica por tenant sin generar tráfico. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

Presupuesto divide el instante en periodos y deniega cuando costo supera saldo.

## Demostración verificada

```bash
python3 -B codigo/cuotas.py
```

Salida obtenida (en integración se resume):

```text
[(True, 1), (False, 1), (True, 1), (True, 1)]
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from cuotas import *
p=Presupuesto(3,10)
assert p.consumir("A",0,2)==(True,1)
assert p.consumir("A",1,2)==(False,1)
assert p.consumir("B",1,2)==(True,1)
assert p.consumir("A",10,3)==(True,0)
print("saldo separado y frontera de periodo comprobados")
PY
```

Salida comprobada:

```text
saldo separado y frontera de periodo comprobados
```

Compara t=9 y t=10 con un modelo nuevo. No extrapoles rendimiento ni límites distribuidos.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Cuotas -v
```

El filtro equivalente en modo quiet ejecutó 7 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
