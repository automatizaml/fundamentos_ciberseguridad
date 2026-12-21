# Laboratorio G — Reverse proxy, identidad del borde y reescritura de rutas

[Volver al módulo](../README.md) · [Teoría](../07-proxy.md) · [Código](../codigo/proxy.py)

## Objetivo, alcance y arquitectura

Comprobar procedencia de contexto público de borde sin reenviar tráfico. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

Salto usa un peer simbólico previamente verificado; contexto exige valores públicos fijos y url_publica rutas permitidas.

## Demostración verificada

```bash
python3 -B codigo/proxy.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'edge': 'https://app.lab.test/portal/inicio', 'directo': None}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from proxy import *
from dataclasses import replace
assert url_publica(EDGE,"/inicio")=="https://app.lab.test/portal/inicio"
assert contexto(replace(EDGE,peer="directo")) is None
assert contexto(replace(EDGE,host="otro.lab.test")) is None
assert url_publica(EDGE,"/otra") is None
print("solo salto de borde de aula, host y prefijo aprobados")
PY
```

Resultado observado:

```text
solo salto de borde de aula, host y prefijo aprobados
```

Modela transformaciones de prefijo. Nunca consideres la cadena peer como autenticación real, ni sustituyas el modelo por un proxy configurable.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k Proxy -v
```

Filtro equivalente en modo quiet: 6 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
