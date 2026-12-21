# Laboratorio C — Cobertura

[Volver al módulo](../README.md) · [Teoría](../04-cobertura.md) · [Código](../codigo/cobertura.py)

## Objetivo, alcance y arquitectura

Separar cobertura, aprobaciones y casos no ejecutados con denominador fijo. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

medir rechaza casos fuera del universo o duplicados; el denominador de ejecución excluye bloqueados y pendientes.

## Demostración verificada

```bash
python3 -B codigo/cobertura.py
```

Salida obtenida (en integración se resume):

```text
{'plan': 5, 'ejecutados': 3, 'pasa': 2, 'falla': 1, 'bloqueado': 1, 'pendiente': 1, 'cobertura': 0.6, 'pasa_sobre_ejecutados': 0.6666666666666666, 'pasa_sobre_plan': 0.4}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from cobertura import *
r=medir(["a","b","c","d","e"],{"a":"PASA","b":"PASA","c":"FALLA","d":"BLOQUEADO"})
assert r["cobertura"]==3/5 and r["pasa_sobre_ejecutados"]==2/3
assert r["pasa_sobre_plan"]==2/5
assert medir([], {})["cobertura"] is None
print(r)
PY
```

Salida comprobada:

```text
{'plan': 5, 'ejecutados': 3, 'pasa': 2, 'falla': 1, 'bloqueado': 1, 'pendiente': 1, 'cobertura': 0.6, 'pasa_sobre_ejecutados': 0.6666666666666666, 'pasa_sobre_plan': 0.4}
```

Añade un caso planificado sin observación y vuelve a calcular; no presentar bloqueados como éxitos.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Cobertura -v
```

El filtro equivalente en modo quiet ejecutó 7 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
