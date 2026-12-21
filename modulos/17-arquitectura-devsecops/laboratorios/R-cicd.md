# Laboratorio R — DevSecOps: pipeline, separación de privilegios y revisión

[Volver al módulo](../README.md) · [Teoría](../18-cicd.md) · [Código](../codigo/cicd.py)

## Objetivo, alcance y arquitectura

Revisar plan declarativo de permisos, dependencias y referencias. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

revisar requiere tres jobs y permisos mínimos de lectura; comprueba forma de pines, no ejecuta acciones o workflows.

## Demostración verificada

```bash
python3 -B codigo/cicd.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'base': [], 'variante': ['verify:permisos']}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from cicd import *
assert revisar(PLAN)==[]
assert revisar({**PLAN,"verify":{**PLAN["verify"],"permisos":["contents:write"]}})==["verify:permisos"]
assert revisar({**PLAN,"build":{**PLAN["build"],"acciones":["fixture/accion@v1"]}})==["build:pin"]
assert revisar({**PLAN,"gate":{**PLAN["gate"],"deps":["verify"]}})==["gate:dependencias"]
print("plan simbólico, permisos, pin móvil y dependencia contrastados")
PY
```

Resultado observado:

```text
plan simbólico, permisos, pin móvil y dependencia contrastados
```

Los nombres y pines de ejemplo no corresponden a acciones reales. No crear workflows ni usar tokens.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k CICD -v
```

Filtro equivalente en modo quiet: 7 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
