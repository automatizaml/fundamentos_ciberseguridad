# Laboratorio 25 — Vex

[Índice](../README.md) · Lecciones: [33](../33-scanner.md), [34](../34-vex.md) · [Código](../codigo/vex.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Contrasta igualdad de artifact, component, id y aprobación/vencimiento. Lee la función demo y la clase de prueba VEX en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/vex.py
python3 -B -m unittest discover -s tests -p test_container22.py -k VEX -q
~~~

Salida real:

~~~text
{'sin': 'BLOQUEAR', 'vigente': 'EXCEPCION_REVISADA', 'vencida': 'BLOQUEAR'}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Control negativo y variación

Otra imagen o tiempo igual a expiry bloquean; excepción sin evidencia bloquea. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
