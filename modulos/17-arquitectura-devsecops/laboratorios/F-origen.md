# Laboratorio F — Arquitectura del navegador: origen, CORS y límites de confianza

[Volver al módulo](../README.md) · [Teoría](../06-origen.md) · [Código](../codigo/origen.py)

## Objetivo, alcance y arquitectura

Comparar orígenes web y decisiones de una política CORS simbólica. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

origen restringe host .test, sin path/query; normaliza puerto; cors verifica allowlist, método y cabeceras. Ninguna URL se consulta.

## Demostración verificada

```bash
python3 -B codigo/origen.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'igual': True, 'permitido': {'Access-Control-Allow-Origin': 'https://app.lab.test', 'Vary': 'Origin'}, 'otro': None}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from origen import *
assert origen("https://app.lab.test")==origen("https://app.lab.test:443")
assert origen("http://app.lab.test")!=origen("https://app.lab.test")
assert cors("https://app.lab.test","POST",("Content-Type",),True)["Access-Control-Allow-Credentials"]=="true"
assert cors("https://otro.lab.test","GET") is None
assert cors("https://app.lab.test","PUT") is None
print("origen efectivo y política exacta comprobados")
PY
```

Resultado observado:

```text
origen efectivo y política exacta comprobados
```

Discute qué significa negar lectura CORS y por qué no equivale a impedir una operación en el servidor.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k Origen -v
```

Filtro equivalente en modo quiet: 16 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
