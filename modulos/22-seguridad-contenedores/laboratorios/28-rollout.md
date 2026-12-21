# Laboratorio 28 — Rollout

[Índice](../README.md) · Lecciones: [41](../41-rollout.md) · [Código](../codigo/rollout.py)

**Modalidad:** Mecanismo nativo o biblioteca real con fixtures. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

SQLite UPDATE condicionado a digest/revision en una transacción. Lee la función demo y la clase de prueba Rollout en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/rollout.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Rollout -q
~~~

Salida real:

~~~text
{'rollback': True, 'promovido': True, 'stale_rechazado': True, 'revision': 1}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.002s

OK
~~~

## Control negativo y variación

Fallo de salud revierte, revisión obsoleta o digest fuera del fixture se rechazan. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
