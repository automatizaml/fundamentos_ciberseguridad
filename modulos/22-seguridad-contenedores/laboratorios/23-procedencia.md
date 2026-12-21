# Laboratorio 23 — Procedencia

[Índice](../README.md) · Lecciones: [31](../31-registry.md), [36](../36-slsa.md), [40](../40-pipeline.md) · [Código](../codigo/procedencia.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Compara digest, source commit, builder, buildType y materiales. Lee la función demo y la clase de prueba Procedencia en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/procedencia.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Procedencia -q
~~~

Salida real:

~~~text
{'contrato': True, 'otro_builder': False, 'otro_commit': False}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
~~~

## Control negativo y variación

Cambiar source o builder falla aunque otros campos válidos; no firma por sí misma. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
