# Laboratorio J — Cache

[Volver al módulo](../README.md) · [Teoría](../11-cache.md) · [Código](../codigo/cache_control.py)

## Objetivo, alcance y arquitectura

Validar autorización fresca y versión antes de reutilizar metadatos. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

Cache compone clave por tenant y sujeto; incluso un hit exige permiso actual.

## Demostración verificada

```bash
python3 -B codigo/cache_control.py
```

Salida obtenida (en integración se resume):

```text
{'propio': 'Informe A', 'otro_tenant': None, 'nueva_version': None, 'invalidado': 1}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from dataclasses import replace
from cache_control import *
from permisos import *
c=Cache();s=sujetos()["ANA"];r=Recurso("D-1","A","ANA","aprobado")
assert c.poner(s,r,2,"p1","Informe A")
assert c.obtener(s,r,2,"p1")=="Informe A"
assert c.obtener(replace(s,activo=False),r,2,"p1") is None
assert c.obtener(s,r,3,"p1") is None
assert c.obtener(s,r,2,"p2") is None
assert c.invalidar("B","D-1")==0
assert c.invalidar("A","D-1")==1
print("revocación, revisión, versión e invalidación por ámbito comprobadas")
PY
```

Salida comprobada:

```text
revocación, revisión, versión e invalidación por ámbito comprobadas
```

Evalúa la necesidad de obtener contexto actual: el modelo no valida sincronía de fuentes de identidad.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Cache -v
```

El filtro equivalente en modo quiet ejecutó 8 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
