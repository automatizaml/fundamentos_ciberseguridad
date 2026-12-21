# Laboratorio F — Repositorio

[Volver al módulo](../README.md) · [Teoría](../07-persistencia.md) · [Código](../codigo/repositorio.py)

## Objetivo, alcance y arquitectura

Usar SQLite real en memoria y comprobar la identidad compuesta. Python 3.12 estándar, desde la raíz del módulo en entorno propio, aislado y sin red. Todos los ejemplos son datos de aula. No instalar servicios ni usar datos, cuentas o bases reales.

preparar habilita FK y carga datos ficticios; buscar enlaza parámetros; actualizar exige versión y estado esperados.

## Demostración verificada

```bash
python3 -B codigo/repositorio.py
```

Salida obtenida (en integración se resume):

```text
{'A': 'Informe A', 'B': 'Informe B', 'ausente': None}
```

## Experimento guiado

```bash
PYTHONPATH=codigo python3 -B - <<'PY'
import sqlite3
from repositorio import *
c=preparar()
try:
    assert buscar(c,"A","D-1")[1]=="Informe A"
    b=buscar(c,"B","D-1")
    assert buscar(c,"A","D-2") is None
    r,_,v=buscar(c,"A","D-1")
    assert actualizar(c,r,v,"revision")
    assert not actualizar(c,r,v,"revision")
    assert buscar(c,"B","D-1")==b
    try:c.execute("INSERT INTO documento VALUES(?,?,?,?,?,?)",("A","D-3","DANI","X","borrador",1))
    except sqlite3.IntegrityError:pass
    else:raise AssertionError("FK")
    print("CAS correcto, B intacto, FK compuesta rechazada")
finally:c.close()
PY
```

Salida comprobada:

```text
CAS correcto, B intacto, FK compuesta rechazada
```

Verifica que el mismo id representa objetos distintos. No uses bases de datos externas ni extrapoles a RLS.

## Prueba negativa y recuperación

```bash
python3 -B -m unittest discover -s tests -k Repositorio -v
```

El filtro equivalente en modo quiet ejecutó 7 métodos sin fallas. Revisa al menos una prueba negativa y explica su oráculo. Ante diferencias, verifica el directorio, revisión, versión de Python y fixture antes de repetir. Cierra las conexiones propias de memoria cuando aplique; no hay servicios ni datos reales que recuperar.

## Entrega y evaluación

Registra comando, versión, resultado esperado/observado y caso negativo. Explica el mecanismo y al menos un límite de inferencia. Una ejecución bloqueada o ausente se documenta como tal; no modificar el oráculo para forzar el pase.
