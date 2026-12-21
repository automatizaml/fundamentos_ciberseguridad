# Laboratorio U — Proyecto integrador: arquitectura y cadena DevSecOps del SaaS de aula

[Volver al módulo](../README.md) · [Teoría](../21-integrador.md) · [Código](../codigo/integrador.py)

## Objetivo, alcance y arquitectura

Ejecutar pipeline local y preservar la identidad de candidato y evidencias incompletas. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

ejecutar une DFD, trazabilidad, configuración, análisis, ZIP y procedencia; la compuerta queda pendiente. No despliega ni ejecuta el ZIP.

## Demostración verificada

```bash
python3 -B codigo/integrador.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{
  "revision": "47670507d10af95314f3de043d1c9c65ca7afe408baac1da7230deb674d81bb1",
  "artefacto": "0fd44e625e3b6773eaef11ac1ee5c0fee8c416af7122cea5355a6bdbe6c01163",
  "controles": {
    "dfd": "PASA",
    "trazabilidad": "PENDIENTE",
    "config": "PASA",
    "sast": "PASA",
    "sca": "PASA",
    "sbom": "PASA",
    "archivo": "PASA",
    "procedencia": "BLOQUEADO",
    "cicd": "PASA",
    "contrato": "PASA"
  },
  "gate": "PENDIENTE",
  "candidato_distinto": "ARTEFACTO_DISTINTO"
}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from integrador import ejecutar
r=ejecutar()
assert r["cruces"]==9
assert r["trazabilidad"]["pasa"]==5 and r["trazabilidad"]["requisitos"]==10
assert sum(x=="PASA" for x in r["controles"].values())==8
assert r["controles"]["procedencia"]=="BLOQUEADO"
assert r["gate"]=="PENDIENTE"
assert r["candidato_distinto"]=="ARTEFACTO_DISTINTO"
assert r==ejecutar()
print("5 requisitos de 10, 8 checks de 10, gate pendiente; identidad verificada")
PY
```

Resultado observado:

```text
5 requisitos de 10, 8 checks de 10, gate pendiente; identidad verificada
```

No confundir checks del modelo con controles reales de un sistema. Las pruebas de arquitectura no verifican ejecución del ZIP; la autenticidad externa permanece bloqueada.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k Integrador -v
```

Filtro equivalente en modo quiet: 7 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
