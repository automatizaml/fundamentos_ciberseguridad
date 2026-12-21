# Laboratorio 07 — Sonda

[Índice](../README.md) · Lecciones: [09](../09-pid1.md), [46](../46-sonda.md) · [Código](../codigo/sonda.py)

**Modalidad:** Mecanismo nativo o biblioteca real con fixtures. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

GCC -static del C fijo, readelf verifica ausencia de INTERP y ejecución de cuatro booleanos. Lee la función demo y la clase de prueba Sonda en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/sonda.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Sonda -q
~~~

Salida real:

~~~text
{'sin_interp': True, 'no_root': True, 'gid_no_root': True, 'nnp_observado': True, 'root_ro_observado': True, 'docker': False}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.081s

OK
~~~

## Control negativo y variación

Retener resultado no-root/observaciones; no hay Docker. Para runtime, seguir guía sólo VM aislada; sin relax de restricciones. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
