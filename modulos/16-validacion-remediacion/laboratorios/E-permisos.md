# Laboratorio E — Permisos

[Volver al módulo](../README.md) · [Teoría](../06-politica.md) · [Código](../codigo/permisos.py)

## Objetivo, alcance y arquitectura

Contrastar acciones autorizadas de sujetos sintéticos sobre el mismo recurso. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

permitido aplica tenant, activo, rol y estado antes de reglas por acción. Las identidades son fixtures internos.

## Demostración verificada

```bash
python3 -B codigo/permisos.py
```

Salida obtenida (en integración se resume):

```text
{'ANA': False, 'BETO': True, 'CLARA': False, 'DANI': False, 'ELI': False}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from permisos import *
s=sujetos();r=Recurso("D-1","A","ANA","revision")
assert permitido(s["BETO"],r,"aprobar")
for actor in ("ANA","CLARA","DANI","ELI"):
    assert not permitido(s[actor],r,"aprobar")
assert not permitido(Sujeto("ANA","A","revisor"),r,"aprobar")
print("solo BETO aprueba; revisor propietario tampoco aprueba")
PY
```

Salida comprobada:

```text
solo BETO aprueba; revisor propietario tampoco aprueba
```

Consulta el oráculo de 80 celdas en tests. Explica cómo se conserva la separación de funciones.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Permisos -v
```

El filtro equivalente en modo quiet ejecutó 6 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
