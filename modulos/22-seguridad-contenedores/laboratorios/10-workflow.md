# Laboratorio 10 — Workflow

[Índice](../README.md) · Lecciones: [14](../14-daemon-rootless.md), [38](../38-github-actions.md), [39](../39-runners.md) · [Código](../codigo/workflow.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Revisa permisos, evento, runner, secretos y acción fijada. Lee la función demo y la clase de prueba Workflow en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/workflow.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Workflow -q
~~~

Salida real:

~~~text
{'pr': [], 'mutado': ['permisos', 'pin']}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Control negativo y variación

Token write, tag mutable, runner persistente, trigger privilegiado y secrets de fixture se rechazan. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
