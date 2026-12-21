# Laboratorio I — Contexto de identidad, multitenancy y trabajos asíncronos

[Volver al módulo](../README.md) · [Teoría](../09-contexto.md) · [Código](../codigo/contexto.py)

## Objetivo, alcance y arquitectura

Revisar tenant y alcance de un trabajo asíncrono y su revocación. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

crear usa identidades de fixture; verificar vuelve a evaluar atributos actuales, sin autenticación ni broker.

## Demostración verificada

```bash
python3 -B codigo/contexto.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'valido': True, 'otro': True, 'ausente': True}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from contexto import *
from dataclasses import replace
t=crear("AUTOR-A","A","D-1","resumir")
assert verificar(t)
assert crear("AUTOR-A","B","D-1","resumir") is None
assert crear("AUTOR-A","A","D-2","resumir") is None
ids={**IDENTIDADES,"AUTOR-A":replace(IDENTIDADES["AUTOR-A"],activo=False)}
assert not verificar(t,ids)
print("contexto válido, otro tenant/recurso y revocación rechazados")
PY
```

Resultado observado:

```text
contexto válido, otro tenant/recurso y revocación rechazados
```

El resultado no prueba autorización en PostgreSQL, en un agente real o integridad de mensajes. Explica la evidencia faltante.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k Contexto -v
```

Filtro equivalente en modo quiet: 9 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
