# Laboratorio S — Quality gate, evidencia vinculada y criterios de excepción

[Volver al módulo](../README.md) · [Teoría](../19-gate.md) · [Código](../codigo/gate.py)

## Objetivo, alcance y arquitectura

Vincular cada control al mismo par de digests y separar revisión humana. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

evaluar exige identidad, conjunto completo y evidencia coherente; un control no PASA mantiene pendiente.

## Demostración verificada

```bash
python3 -B codigo/gate.py
```

Salida obtenida (en U se resumen campos de salida):

```text
['REVISION_HUMANA', 'ARTEFACTO_DISTINTO']
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from gate import *
from dataclasses import replace
r="a"*64;z="b"*64;e=[Evidencia(k,r,z,"PASA") for k in sorted(CHECKS)]
assert evaluar(e,r,z,r,z,False)=="REVISION_HUMANA"
assert evaluar(e,r,z,r,"c"*64,False)=="ARTEFACTO_DISTINTO"
assert evaluar(e[:-1],r,z,r,z,True)=="COBERTURA_INCOMPLETA"
assert evaluar([replace(e[0],resultado="BLOQUEADO")]+e[1:],r,z,r,z,True)=="PENDIENTE"
print("sin aprobar por ausencia de evidencia, incluso con bandera True")
PY
```

Resultado observado:

```text
sin aprobar por ausencia de evidencia, incluso con bandera True
```

No sustituir evidencia por etiquetas elegidas a conveniencia. La aprobación booleana no representa firma ni autorización real.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k Gate -v
```

Filtro equivalente en modo quiet: 9 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
