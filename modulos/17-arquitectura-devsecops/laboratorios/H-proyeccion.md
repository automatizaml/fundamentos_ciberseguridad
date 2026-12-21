# Laboratorio H — SSR, BFF, frontend y proyección mínima de datos

[Volver al módulo](../README.md) · [Teoría](../08-proyeccion.md) · [Código](../codigo/proyeccion.py)

## Objetivo, alcance y arquitectura

Verificar que el DTO mantiene una lista positiva de campos. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

proyectar escoge perfiles de salida internos, comprueba tipos requeridos y no incorpora campos nuevos por defecto.

## Demostración verificada

```bash
python3 -B codigo/proyeccion.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'publico': {'id': 'D-1', 'estado': 'aprobado'}, 'vista': {'id': 'D-1', 'estado': 'aprobado', 'titulo': 'Informe A'}, 'desconocido': None}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from proyeccion import *
esperado={"id":"D-1","estado":"aprobado"}
assert proyectar(REGISTRO,"publico")==esperado
assert proyectar({**REGISTRO,"nuevo":"dato ficticio"},"publico")==esperado
assert "cuerpo" not in proyectar(REGISTRO,"vista")
assert proyectar(REGISTRO,"otro") is None
print("proyección mínima e independencia de campos nuevos")
PY
```

Resultado observado:

```text
proyección mínima e independencia de campos nuevos
```

El nombre del perfil público define forma en este ejemplo, no un permiso para publicar datos reales. No hace autenticación.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k Proyeccion -v
```

Filtro equivalente en modo quiet: 6 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
