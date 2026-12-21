# Laboratorio 16 — Dockerfile

[Índice](../README.md) · Lecciones: [21](../21-dockerfile.md), [22](../22-multistage.md) · [Código](../codigo/dockerfile.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Identifica las cinco líneas del perfil, digest ficticio y usuario. Lee la función demo y la clase de prueba Dockerfile en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/dockerfile.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Dockerfile -q
~~~

Salida real:

~~~text
{'aceptado': [], 'rechazado': ['base', 'fuera_perfil', 'usuario']}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Control negativo y variación

Cambio a tag o root, omitir COPY o añadir línea fuera del conjunto deben marcarse. No construir mutación. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
