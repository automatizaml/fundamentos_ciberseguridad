# Laboratorio H — App

[Volver al módulo](../README.md) · [Teoría](../09-transacciones.md) · [Código](../codigo/app.py)

## Objetivo, alcance y arquitectura

Observar una transacción real y la recuperación tras una excepción de aula. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

Portal abre una transacción, lee el recurso por tenant, aplica política, actualiza y registra. FalloAula se inyecta solo entre UPDATE e INSERT.

## Demostración verificada

```bash
python3 -B codigo/app.py
```

Salida obtenida (en integración se resume):

```text
[(404, {'error': 'no disponible'}), (200, {'id': 'D-1', 'estado': 'revision', 'version': 2}), (503, {'error': 'temporal'}), (200, {'id': 'D-1', 'estado': 'aprobado', 'version': 3}), (200, {'id': 'D-1', 'titulo': 'Informe A', 'estado': 'aprobado', 'version': 3})]
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from app import Portal
p=Portal()
try:
    assert p.operar("ANA","D-1","enviar",1)[0]==200
    antes=p.estado();eventos=p.eventos()
    assert p.operar("BETO","D-1","aprobar",2,True)[0]==503
    assert p.estado()==antes and p.eventos()==eventos
    assert not p.c.in_transaction
    assert p.operar("BETO","D-1","aprobar",2)[0]==200
    print("rollback comprobado; reintento autorizado confirma v3")
finally:p.cerrar()
PY
```

Salida comprobada:

```text
rollback comprobado; reintento autorizado confirma v3
```

Compara todos los documentos y eventos, no solo 503. No es prueba de caída de disco, red o concurrencia.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Aplicacion -v
```

El filtro equivalente en modo quiet ejecutó 15 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
