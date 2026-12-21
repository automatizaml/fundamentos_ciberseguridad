# Laboratorio P — Cambio

[Volver al módulo](../README.md) · [Teoría](../17-liberacion.md) · [Código](../codigo/cambio.py)

## Objetivo, alcance y arquitectura

Aplicar una compuerta de liberación simbólica, sin desplegar. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

puerta verifica controles requeridos y artefacto igual, e impide declarar liberación automática.

## Demostración verificada

```bash
python3 -B codigo/cambio.py
```

Salida obtenida (en integración se resume):

```text
['CANDIDATO_A_APROBACION', 'DETENER', 'ARTEFACTO_DISTINTO']
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from cambio import *
c={k:"PASA" for k in REQUERIDOS}
assert puerta(c,"a","a")=="CANDIDATO_A_APROBACION"
assert puerta(c,"a","b")=="ARTEFACTO_DISTINTO"
assert puerta({**c,"restore":"FALLA"},"a","a")=="DETENER"
assert puerta({**c,"restore":"BLOQUEADO"},"a","a")=="PENDIENTE"
assert puerta(c,"a","a",True)=="REVISION_HUMANA"
print("candidato, artefacto distinto, detener, pendiente y revisión humana")
PY
```

Salida comprobada:

```text
candidato, artefacto distinto, detener, pendiente y revisión humana
```

Resuelve el caso de una copia no verificada aunque todos los otros requisitos aprueben. No se modifica infraestructura.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Cambio -v
```

El filtro equivalente en modo quiet ejecutó 6 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
