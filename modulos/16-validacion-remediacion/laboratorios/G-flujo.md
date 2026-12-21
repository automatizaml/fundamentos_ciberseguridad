# Laboratorio G — Flujo

[Volver al módulo](../README.md) · [Teoría](../08-flujo.md) · [Código](../codigo/flujo.py)

## Objetivo, alcance y arquitectura

Comprobar la relación estado-acción-versión. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

decidir evalúa primero permiso y luego versión; el estado de destino pertenece al grafo de transición.

## Demostración verificada

```bash
python3 -B codigo/flujo.py
```

Salida obtenida (en integración se resume):

```text
{'vigente': (200, 'aprobado'), 'desactualizada': (409, None)}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from flujo import *
from permisos import *
s=sujetos();r=Recurso("D-1","A","ANA","revision")
assert decidir(s["BETO"],r,"aprobar",2,2)==(200,"aprobado")
assert decidir(s["BETO"],r,"aprobar",1,2)==(409,None)
assert decidir(s["CLARA"],r,"aprobar",1,2)==(404,None)
print("200 vigente; 409 versión obsoleta autorizada; 404 denegación")
PY
```

Salida comprobada:

```text
200 vigente; 409 versión obsoleta autorizada; 404 denegación
```

Compara el mismo número de versión para un rol permitido y uno no permitido; justifica el orden de controles.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Flujo -v
```

El filtro equivalente en modo quiet ejecutó 5 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
