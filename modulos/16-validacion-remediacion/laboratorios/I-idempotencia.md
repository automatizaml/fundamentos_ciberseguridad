# Laboratorio I — Idempotencia

[Volver al módulo](../README.md) · [Teoría](../10-idempotencia.md) · [Código](../codigo/idempotencia.py)

## Objetivo, alcance y arquitectura

Separar repetición de intención, nuevo ámbito y revocación. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

Libro usa clave compuesta con digest del contenido y vuelve a exigir autorización. No coordina procesos.

## Demostración verificada

```bash
python3 -B codigo/idempotencia.py
```

Salida obtenida (en integración se resume):

```text
[('REPETIR', (200, 2)), ('NUEVO', None), ('CONFLICTO', None)]
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from idempotencia import *
l=Libro();s={"id":"D-1","accion":"enviar","version":1}
l.guardar("A","ANA","K",s,(200,2),True)
assert l.consultar("A","ANA","K",s,True)==("REPETIR",(200,2))
assert l.consultar("A","ANA","K",{**s,"version":2},True)==("CONFLICTO",None)
assert l.consultar("B","DANI","K",s,True)==("NUEVO",None)
assert l.consultar("A","ANA","K",s,False)==("DENEGADO",None)
print("repetición, conflicto, otro ámbito y revocación comprobados")
PY
```

Salida comprobada:

```text
repetición, conflicto, otro ámbito y revocación comprobados
```

Explica por qué no basta el diccionario si hay varios workers y una transacción de negocio.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Idempotencia -v
```

El filtro equivalente en modo quiet ejecutó 8 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
