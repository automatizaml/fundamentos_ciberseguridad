# Laboratorio K — Prueba de contrato HTTP propio y retest

[Índice](../README.md) · [Código](../codigo/http_local.py) · [Pruebas](../tests/test_metodologia.py)

## Objetivo y alcance

Comprobar la política de caché de un servicio HTTP propio efímero, con tres casos fijos. Única práctica de red real, solo 127.0.0.1, puerto asignado por SO. Ejecutar en VM propia aislada sin otros evaluadores; no acepta destinos externos ni datos reales. Usar únicamente los fixtures del módulo. Linux x86_64/Python 3.12.16 comprobado; biblioteca estándar, sin instalación. Trabajar desde la carpeta del módulo en una VM propia aislada. No aportar datos o credenciales de producción.

## Arquitectura y lectura del código

HTTPServer crea instancia propia, Handler responde JSON pequeño según roles ficticios; HTTPConnection no sigue redirecciones; CASOS define tres GET. corregido agrega no-store a /estado. El oráculo verifica identificador, semántica, status y header. No es autenticación, no es scanner.

## 1. Reproducir

```bash
python3 -B codigo/http_local.py
```

Salida registrada (no se imprimen secretos; datos sintéticos):

```text
antes [('T1', 'pasa', 200), ('T2', 'falla', 200), ('T3', 'falla', 403)]
después [('T1', 'pasa', 200), ('T2', 'pasa', 200), ('T3', 'pasa', 403)]
```

## 2. Pruebas automatizadas específicas

```bash
python3 -B -m unittest discover -s tests -k HTTPTest -v
```

Evidencia de ejecución del filtro (modo -q):

```text
----------------------------------------------------------------------
Ran 2 tests in 0.006s

OK
```

## 3. Comprobación guiada

Ejecuta este bloque completo desde la carpeta del módulo, en shell POSIX. No requiere modificar el código.

```bash
PYTHONPATH=codigo python3 -B - <<'PYLAB'
from http_local import ejecutar
assert ejecutar(corregido=False)==[("T1","pasa",200),("T2","falla",200),("T3","falla",403)]
assert ejecutar(corregido=True)==[("T1","pasa",200),("T2","pasa",200),("T3","pasa",403)]
print("comprobación correcta")
PYLAB
```

## 4. Interpretación y modificación controlada

Antes: T1 pasa, T2 y T3 fallan (200/403 sin cabecera). Después: tres pasan con mismos códigos. Prueba en las dos versiones. Si hay timeout o identidad distinta indeterminado; cerrar conexiones y servidor; nunca sustituir por otro destino. Modifica una copia de los valores sintéticos del bloque; predice el resultado antes de ejecutarlo y contrasta. No amplíes el alcance ni aceptes un resultado alterando el oráculo después de observarlo. Si una aserción falla, conserva el diagnóstico y verifica versión/fixture.

## 5. Evidencia, recuperación y evaluación

Anota ID de caso, condición esperada, salida no sensible, resultado y limitación. Un fallo de preparación es indeterminado; no buscar un sustituto externo. El script termina y los objetos efímeros quedan liberados; no afirmar borrado forense. Si has modificado una copia, vuelve a los valores de aula y ejecuta toda la suite. Evalúa 1 punto por reproducir, 1 por predecir el caso negativo, 1 por interpretar evidencia y 1 por declarar un límite.
