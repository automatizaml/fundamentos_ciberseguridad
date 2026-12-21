# Laboratorio J — Segmentación y política de comunicación entre servicios

[Volver al módulo](../README.md) · [Teoría](../10-segmentos.md) · [Código](../codigo/segmentos.py)

## Objetivo, alcance y arquitectura

Comparar conexiones declaradas y desviaciones en un conjunto simbólico. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

permitido exige terna exacta; auditar calcula diferencia de conjuntos. No consulta interfaces ni crea reglas.

## Demostración verificada

```bash
python3 -B codigo/segmentos.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'web_api': True, 'browser_db': False, 'reversa': False, 'auditoria': {'faltantes': [], 'sobrantes': []}}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from segmentos import *
assert permitido("web","api","https")
assert not permitido("browser","db","sql-tls")
assert not permitido("api","web","https")
assert auditar(REGLAS-{("web","api","https")})["faltantes"]==[("web","api","https")]
assert auditar(REGLAS|{("browser","db","sql-tls")})["sobrantes"]==[("browser","db","sql-tls")]
print("incidencias de regla faltante y sobrante identificadas")
PY
```

Resultado observado:

```text
incidencias de regla faltante y sobrante identificadas
```

Las reglas base derivan del DFD, no de un inventario de red. Justifica por qué no demuestra firewall, tráfico ni RLS.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k Segmentos -v
```

Filtro equivalente en modo quiet: 7 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
