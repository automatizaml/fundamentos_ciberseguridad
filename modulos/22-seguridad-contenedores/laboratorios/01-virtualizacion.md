# Laboratorio 01 — Virtualizacion

[Índice](../README.md) · Lecciones: [01](../01-amenazas.md), [03](../03-virtualizacion.md), [42](../42-orquestacion.md) · [Código](../codigo/virtualizacion.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Explica decisión de frontera según kernel y confianza, capacidad y dispositivos. Lee la función demo y la clase de prueba Virtualizacion en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/virtualizacion.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Virtualizacion -q
~~~

Salida real:

~~~text
{'parseador_no_confiable': 'VM', 'api': 'CONTENEDOR_EVALUAR', 'sin_capacidad': 'REVISAR_CAPACIDAD'}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Control negativo y variación

Caso sin capacidad para workload no confiable devuelve REVISAR_CAPACIDAD; no confiar automáticamente en contenedor. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
