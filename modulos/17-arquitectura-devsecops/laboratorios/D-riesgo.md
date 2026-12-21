# Laboratorio D — Priorización de diseño, incertidumbre y riesgo residual

[Volver al módulo](../README.md) · [Teoría](../04-riesgo.md) · [Código](../codigo/riesgo.py)

## Objetivo, alcance y arquitectura

Aplicar la matriz ordinal y distinguir residual hipotético de evidencia. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

nivel valida la escala o incertidumbre; residual requiere resultado PASA para mostrar la estimación posterior.

## Demostración verificada

```bash
python3 -B codigo/riesgo.py
```

Salida obtenida (en U se resumen campos de salida):

```text
[{'inicial': 'CRITICO', 'residual': 'MEDIO'}, {'inicial': 'CRITICO', 'residual': 'NO_VERIFICADO'}]
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from riesgo import *
assert nivel(Valor(3,3))=="CRITICO"
assert nivel(Valor(None,2))=="INCIERTO"
assert residual(Valor(3,3),Valor(3,1),"PASA")["residual"]=="MEDIO"
assert residual(Valor(3,3),Valor(3,1),"BLOQUEADO")["residual"]=="NO_VERIFICADO"
print("crítico inicial; residual estimado medio solo con evidencia")
PY
```

Resultado observado:

```text
crítico inicial; residual estimado medio solo con evidencia
```

La matriz no es una probabilidad ni una evaluación de un activo real. Describe la justificación de cada dimensión.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k Riesgo -v
```

Filtro equivalente en modo quiet: 6 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
