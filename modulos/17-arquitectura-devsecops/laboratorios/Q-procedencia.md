# Laboratorio Q — Procedencia, SLSA y cadena de confianza del build

[Volver al módulo](../README.md) · [Teoría](../17-procedencia.md) · [Código](../codigo/procedencia.py)

## Objetivo, alcance y arquitectura

Comparar una declaración local con los materiales y salida del build. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

declarar registra hashes, builder simbólico y formato; verificar comprueba identidad y miembros del ZIP.

## Demostración verificada

```bash
python3 -B codigo/procedencia.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'coincide': True, 'otro': False, 'autenticada': False}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from artefacto import *
from procedencia import *
f=fuentes();z=construir_zip(f);p=declarar(f,z)
assert verificar(p,f,z)
assert not verificar({**p,"builder":"otro"},f,z)
otro=construir_zip({**f,"README.txt":b"otro"})
assert not verificar(declarar(f,otro),f,otro)
print("consistencia comprobada; autenticidad no demostrada")
PY
```

Resultado observado:

```text
consistencia comprobada; autenticidad no demostrada
```

Una declaración recalculada por el mismo constructor puede ser consistente. No asignar nivel SLSA o firma inexistente.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k Procedencia -v
```

Filtro equivalente en modo quiet: 6 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
