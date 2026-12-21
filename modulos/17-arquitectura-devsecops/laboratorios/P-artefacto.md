# Laboratorio P — Artefactos reproducibles, hashes y promoción por contenido

[Volver al módulo](../README.md) · [Teoría](../16-artefacto.md) · [Código](../codigo/artefacto.py)

## Objetivo, alcance y arquitectura

Construir un ZIP real reproducible en memoria y comprobar cada miembro. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

fuentes da cuatro bytes fijos; construir_zip ordena y fija metadatos; comprobar limita formato, entradas y hash. No extraer ni ejecutar.

## Demostración verificada

```bash
python3 -B codigo/artefacto.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'sha256': '0fd44e625e3b6773eaef11ac1ee5c0fee8c416af7122cea5355a6bdbe6c01163', 'bytes': 1049, 'repetible': True, 'manifiesto': True}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from artefacto import *
f=fuentes();z=construir_zip(f)
assert z==construir_zip(dict(reversed(list(f.items()))))
assert comprobar(z,manifiesto(f))
assert not comprobar(z,manifiesto({**f,"README.txt":b"otro"}))
assert not comprobar(b"no zip",manifiesto(f))
print("ZIP:",len(z),"bytes; sha256:",sha(z))
PY
```

Resultado observado:

```text
ZIP: 1049 bytes; sha256: 0fd44e625e3b6773eaef11ac1ee5c0fee8c416af7122cea5355a6bdbe6c01163
```

El digest de estos bytes no autentica el constructor. La reproducibilidad observada es en el entorno indicado.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k Artefacto -v
```

Filtro equivalente en modo quiet: 10 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
