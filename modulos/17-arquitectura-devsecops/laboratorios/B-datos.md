# Laboratorio B — Activos, clasificación y recorrido del dato

[Volver al módulo](../README.md) · [Teoría](../02-datos.md) · [Código](../codigo/datos.py)

## Objetivo, alcance y arquitectura

Seleccionar información por finalidad y ámbito sin usar datos reales. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

La función autorizar exige clasificación válida, mismo tenant y propósito permitido; seleccionar devuelve nombres, no contenido.

## Demostración verificada

```bash
python3 -B codigo/datos.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'vista': ('id', 'estado', 'titulo'), 'audit': ('id', 'estado'), 'otro': ()}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from datos import *
assert seleccionar(CAMPOS,"vista","confidencial","A","A")==("id","estado","titulo")
assert seleccionar(CAMPOS,"auditoria","interno","A","A")==("id","estado")
assert seleccionar(CAMPOS,"vista","restringido","A","B")==()
assert seleccionar(CAMPOS,"lectura","confidencial","A","A")==()
print("minimización por finalidad y techo; otro ámbito sin campos")
PY
```

Resultado observado:

```text
minimización por finalidad y techo; otro ámbito sin campos
```

Un techo alto no habilita una finalidad no autorizada. Diseña otro campo ficticio con finalidad distinta.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k Datos -v
```

Filtro equivalente en modo quiet: 8 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
