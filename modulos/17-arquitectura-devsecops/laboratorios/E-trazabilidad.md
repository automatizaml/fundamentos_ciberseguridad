# Laboratorio E — Trazabilidad de requisitos, controles y evidencias

[Volver al módulo](../README.md) · [Teoría](../05-trazabilidad.md) · [Código](../codigo/trazabilidad.py)

## Objetivo, alcance y arquitectura

Identificar vacíos de planificación y de ejecución en diez requisitos. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

medir conserva requisitos únicos, mapa de prueba y observación; no inventa observación.

## Demostración verificada

```bash
python3 -B codigo/trazabilidad.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'requisitos': 10, 'con_prueba': 10, 'pasa': 1}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from trazabilidad import *
from stride import AMENAZAS
a=medir(AMENAZAS,MAPA,{"P01":"PASA"})
assert a["con_prueba"]==10 and a["pasa"]==1
b=medir(AMENAZAS,{k:v for k,v in MAPA.items() if k!="R01"},{})
assert b["con_prueba"]==9 and ("R01",None,"SIN_PRUEBA") in b["filas"]
assert ("R02","P02","NO_EJECUTADO") in b["filas"]
print("diez requisitos; diferencia entre sin prueba y no ejecutado")
PY
```

Resultado observado:

```text
diez requisitos; diferencia entre sin prueba y no ejecutado
```

No confundir número de requisitos mapeados y requisitos verificados. Registra impedimentos de evidencia.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k Trazabilidad -v
```

Filtro equivalente en modo quiet: 6 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
