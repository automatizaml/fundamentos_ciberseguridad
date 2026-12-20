# Laboratorio H — Manifiesto, conjunto exacto y bytes

[Índice](../README.md) · [Código](../codigo/evidencia.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Proteger consistencia de metadatos de aula y detectar cambios; no autenticar firmante. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

sintetizar aplica esquema cerrado, tipos e IDs, serializa JSON determinista de ese perfil. manifiesto incluye ID, tamaño y SHA-256 de bytes, verificar compara todo el conjunto. No lee archivos ni material real.

## 1. Reproducir

```bash
python3 -B codigo/evidencia.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
(True, False, 55)
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k EvidenciaTest -v
```

Evidencia de ejecución del filtro (modo -q):

```text
----------------------------------------------------------------------
Ran 9 tests in 0.000s

OK
```

## 3. Comprobación guiada

Ejecuta este bloque completo desde la carpeta del módulo, en shell POSIX. No requiere modificar el código.

```bash
PYTHONPATH=codigo python3 -B - <<'PYLAB'
from evidencia import *
b=sintetizar({"caso":"T1","build":"B1","estado":"pasa","codigo":403})
m=manifiesto({"E1":b})
assert verificar({"E1":b},m)
assert not verificar({"E1":b+b"!"},m)
assert not verificar({},m)
assert not verificar({"E1":b,"E2":b"x"},m)
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

Demo: (True, False, 55). Añade un byte, elimina o agrega entrada; verificar rechaza. Si recalculas manifiesto sobre evidencia alterada no tienes referencia confiable: explicar. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
