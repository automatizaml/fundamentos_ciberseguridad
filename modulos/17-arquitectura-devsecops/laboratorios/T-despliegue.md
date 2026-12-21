# Laboratorio T — Liberación progresiva, migración y rollback como decisiones de arquitectura

[Volver al módulo](../README.md) · [Teoría](../20-despliegue.md) · [Código](../codigo/despliegue.py)

## Objetivo, alcance y arquitectura

Aplicar decisión canary sobre ventanas hipotéticas. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

decidir verifica contador, aislamiento, compatibilidad, recuperación y umbrales de aula. No origina tráfico o despliegue.

## Demostración verificada

```bash
python3 -B codigo/despliegue.py
```

Salida obtenida (en U se resumen campos de salida):

```text
['CANDIDATO_CONTINUAR', 'REVISAR_REVERSIÓN', 'MUESTRA_INSUFICIENTE']
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from despliegue import *
assert decidir(Ventana(100,1,250,True),True,True)=="CANDIDATO_CONTINUAR"
assert decidir(Ventana(100,2,250,True),True,True)=="REVISAR_REVERSIÓN"
assert decidir(Ventana(99,0,100,True),True,True)=="MUESTRA_INSUFICIENTE"
assert decidir(Ventana(100,0,100,False),True,True)=="DETENER"
assert decidir(Ventana(100,0,100,True),False,True)=="NO_INICIAR"
print("fronteras del ejemplo y prioridad del invariante")
PY
```

Resultado observado:

```text
fronteras del ejemplo y prioridad del invariante
```

Los umbrales son hipotéticos. Define requisitos apropiados, no usar como SLO de producción.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k Despliegue -v
```

Filtro equivalente en modo quiet: 9 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
