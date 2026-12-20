# Laboratorio L — SQLite: control de pertenencia y efectos

[Índice](../README.md) · [Código](../codigo/base_datos.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Verificar filas propias y ausencia de cambios de otro tenant usando base SQLite real en memoria, sin conexión externa. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

crear genera clave compuesta tenant/id y filas de aula; editar usa SQL parametrizado y transacción; vista ordena snapshot. demo modifica A/D1 y después solicita A/D2 (solo B tiene D2), compara snapshot. La identidad es fixture confiable; no es autenticación real ni RLS.

## 1. Reproducir

```bash
python3 -B codigo/base_datos.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
('pasa', 'pasa', True, True)
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k DBTest -v
```

Evidencia de ejecución del filtro (modo -q):

```text
----------------------------------------------------------------------
Ran 4 tests in 0.001s

OK
```

## 3. Comprobación guiada

Ejecuta este bloque completo desde la carpeta del módulo, en shell POSIX. No requiere modificar el código.

```bash
PYTHONPATH=codigo python3 -B - <<'PYLAB'
from base_datos import *
assert demo()==("pasa","pasa",True,True)
db=crear()
try:
    antes=vista(db)
    assert ("LAB-B","D2","ficticio-b2") in antes
    assert editar(db,"LAB-A","D2","otro-ficticio")==0
    assert vista(db)==antes
finally:
    db.close()
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

Resultado ('pasa','pasa',True,True). Verifica que otro tenant tiene D2 y que A no puede editarlo mediante función acordada. No crear bases de producción; cerrar conexión siempre. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
