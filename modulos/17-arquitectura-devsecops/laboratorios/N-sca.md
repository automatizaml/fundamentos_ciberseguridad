# Laboratorio N — SCA, dependencia fijada y aviso aplicable

[Volver al módulo](../README.md) · [Teoría](../14-sca.md) · [Código](../codigo/sca.py)

## Objetivo, alcance y arquitectura

Comparar dependencias sintéticas con dos avisos exactos de aula. Ejecutar desde la raíz del módulo, Python 3.12 estándar, en entorno propio aislado; sin datos reales, instalación o destinos externos.

validar exige forma de lock; comparar clasifica coincidencia y vigencia declarada. No instala ni consulta feeds.

## Demostración verificada

```bash
python3 -B codigo/sca.py
```

Salida obtenida (en U se resumen campos de salida):

```text
{'estado': 'SIN_COINCIDENCIAS_EN_FIXTURE', 'hallazgos': []}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from sca import *
assert comparar(LOCK,AVISOS,True)["estado"]=="SIN_COINCIDENCIAS_EN_FIXTURE"
viejo={**LOCK,"lab-util":{**LOCK["lab-util"],"version":"1.1.0"}}
assert comparar(viejo,AVISOS,True)["hallazgos"]==["LAB-001"]
assert comparar(LOCK,AVISOS,False)["estado"]=="SIN_DATOS_VIGENTES"
print("coincidencia exacta sintética y datos no vigentes separados")
PY
```

Resultado observado:

```text
coincidencia exacta sintética y datos no vigentes separados
```

Los hashes no representan paquetes reales. La modificación de versión es solo metadato de ejercicio; no instalar nada.

## Regresión y recuperación

```bash
python3 -B -m unittest discover -s tests -k SCA -v
```

Filtro equivalente en modo quiet: 7 métodos ejecutados, todos aprobados. Si falla, revisa versión, origen del módulo importado y datos de aula; conserva el oráculo, no lo adaptes al resultado. Solo se usan objetos, bytes o sockets propios efímeros; no se cambia un servicio ni se requiere recuperar infraestructura.

## Entrega

Anota condición inicial, salida, comparación, caso negativo, revisión y limitaciones. Explica el mecanismo técnico, distingue resultado observado de propiedad propuesta y no extrapoles a sistemas reales.
