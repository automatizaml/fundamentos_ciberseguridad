# Laboratorio D — Entrada

[Volver al módulo](../README.md) · [Teoría](../05-entrada.md) · [Código](../codigo/entrada.py)

## Objetivo, alcance y arquitectura

Validar bytes, esquema, Unicode y tipo de versión con datos inocuos. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

carga limita bytes antes del parser, comprueba duplicados y exige exactamente tres campos; texto normaliza NFC.

## Demostración verificada

```bash
python3 -B codigo/entrada.py
```

Salida obtenida (en integración se resume):

```text
{'id': 'D-1', 'titulo': 'Informe de gestión', 'version': 1}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from entrada import *
assert texto("Café")=="Café"
assert len(texto("a"*80))==80
for raw in [b'{"id":"D-1","titulo":"A","version":true}',b'{"id":"D-1","id":"D-2","titulo":"A","version":1}']:
    try: carga(raw)
    except ValueError: pass
    else: raise AssertionError("entrada debía fallar")
print("NFC y frontera 80 correctas; booleano y duplicado rechazados")
PY
```

Salida comprobada:

```text
NFC y frontera 80 correctas; booleano y duplicado rechazados
```

Prueba versiones 1 y 1.0; la validación de entrada no es autorización ni codificación de salida.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Entrada -v
```

El filtro equivalente en modo quiet ejecutó 17 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
