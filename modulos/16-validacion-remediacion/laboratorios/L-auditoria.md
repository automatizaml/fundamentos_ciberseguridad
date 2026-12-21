# Laboratorio L — Auditoria

[Volver al módulo](../README.md) · [Teoría](../13-auditoria.md) · [Código](../codigo/auditoria.py)

## Objetivo, alcance y arquitectura

Comprobar que eventos contienen solo los campos mínimos. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

evento aplica enumeraciones e identificadores; serializar revalida para evitar campos extra.

## Demostración verificada

```bash
python3 -B codigo/auditoria.py
```

Salida obtenida (en integración se resume):

```text
{"accion":"leer","actor":"ANA","correlacion":"C-1","resultado":"denegado","tenant":"A","version":0}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from auditoria import *
e=evento("C-1","ANA","A","leer","denegado",0)
assert set(e)==CAMPOS
try:serializar({**e,"titulo":"Informe A"})
except ValueError:pass
else:raise AssertionError("campo extra")
print(serializar(e))
PY
```

Salida comprobada:

```text
{"accion":"leer","actor":"ANA","correlacion":"C-1","resultado":"denegado","tenant":"A","version":0}
```

Explica por qué un log de éxito revertido sería incorrecto, y cuál es el límite temporal del correlativo.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Auditoria -v
```

El filtro equivalente en modo quiet ejecutó 5 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
