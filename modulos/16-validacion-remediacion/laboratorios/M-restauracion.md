# Laboratorio M — Restauracion

[Volver al módulo](../README.md) · [Teoría](../14-restauracion.md) · [Código](../codigo/restauracion.py)

## Objetivo, alcance y arquitectura

Copiar y verificar un estado de aula sin tocar respaldos reales. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

copiar usa Connection.backup entre dos conexiones de memoria; comprobar evalúa integridad y FK, y se verifica igualdad lógica.

## Demostración verificada

```bash
python3 -B codigo/restauracion.py
```

Salida obtenida (en integración se resume):

```text
{'integridad': True, 'copia_conserva': True, 'difiere_origen': True, 'aislamiento': True}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
from restauracion import *
from repositorio import *
c=preparar();b=copiar(c)
try:
    assert comprobar(b) and huella_estado(c)==huella_estado(b)
    b.execute("UPDATE documento SET version=2 WHERE tenant='A' AND id='D-1'")
    assert buscar(c,"A","D-1")[2]==1
    assert buscar(b,"A","D-1")[2]==2
    print("copia íntegra y conexiones independientes")
finally:c.close();b.close()
PY
```

Salida comprobada:

```text
copia íntegra y conexiones independientes
```

Define qué evidencia externa faltaría para recuperar un SaaS completo. No se mide RTO/RPO real.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Restauracion -v
```

El filtro equivalente en modo quiet ejecutó 3 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
