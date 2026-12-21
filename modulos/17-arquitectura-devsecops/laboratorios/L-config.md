# Laboratorio L — Configuración como código y baseline de contenedores

[Volver al módulo](../README.md) · [Teoría](../12-config.md) · [Código](../codigo/config.py)

## Objetivo, alcance y arquitectura

Inspeccionar un baseline declarativo de servicio interno de aula. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

revisar exige imagen de digest de forma válida, UID, privilegios, red, referencias y salud. No ejecuta contenedores.

## Demostración verificada

```bash
python3 -B codigo/config.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'base': [], 'variante': ['uid', 'publicacion']}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from config import *
assert revisar(BASE)==[]
assert revisar({**BASE,"uid":0,"publicaciones":[8080]})==["uid","publicacion"]
assert revisar({**BASE,"imagen":"lab-app:latest"})==["imagen"]
assert revisar({**BASE,"rootfs_lectura":False})==["rootfs"]
print("baseline declarativo y tres desviaciones de ejemplo")
PY
```

Resultado observado:

```text
baseline declarativo y tres desviaciones de ejemplo
```

El digest simbólico no corresponde a una imagen, ni el JSON es Compose. Distingue configuración declarada de observada.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k Config -v
```

Filtro equivalente en modo quiet: 11 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
