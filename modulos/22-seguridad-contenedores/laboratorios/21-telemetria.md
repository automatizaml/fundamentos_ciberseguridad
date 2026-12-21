# Laboratorio 21 — Telemetria

[Índice](../README.md) · Lecciones: [29](../29-observabilidad.md) · [Código](../codigo/telemetria.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Proyecta eventos por release con campos permitidos y tiempo válido. Lee la función demo y la clase de prueba Telemetria en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/telemetria.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Telemetria -q
~~~

Salida real:

~~~text
{'eventos': 2, 'errores': 1, 'contenido_omitido': True}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.003s

OK
~~~

## Control negativo y variación

Evento de otra release queda fuera, timestamp negativo rechazado; no exporta message. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
