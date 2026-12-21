# Laboratorio N — Evidencia

[Volver al módulo](../README.md) · [Teoría](../15-evidencia.md) · [Código](../codigo/evidencia.py)

## Objetivo, alcance y arquitectura

Detectar variaciones en una observación y construir manifiesto. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

canonico serializa dominio acotado JSON; manifiesto registra hash por caso sin duplicados.

## Demostración verificada

```bash
python3 -B codigo/evidencia.py
```

Salida obtenida (en integración se resume):

```text
{'digest': '911b8f346616ebdb6c1581f796871b4e5b047a4acf2ac0c0270f8e7beef62635', 'valido': True, 'alterado': False}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from evidencia import *
f={"caso":"C-1","revision":"v2","contrato":"R-01","observacion":"404","resultado":"PASA"}
m=manifiesto([f])
assert verificar([f],m)
assert digest(f)==digest(dict(reversed(list(f.items()))))
assert not verificar([{**f,"resultado":"FALLA"}],m)
assert not verificar([],m)
print("manifiesto válido; cambio y pérdida detectados")
PY
```

Salida comprobada:

```text
manifiesto válido; cambio y pérdida detectados
```

Conserva el manifiesto esperado fuera del material que comparas; en producción requiere ancla confiable y procedimientos.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Evidencia -v
```

El filtro equivalente en modo quiet ejecutó 6 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
