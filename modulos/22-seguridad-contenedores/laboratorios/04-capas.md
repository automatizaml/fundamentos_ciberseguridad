# Laboratorio 04 — Capas

[Índice](../README.md) · Lecciones: [06](../06-capas.md) · [Código](../codigo/capas.py)

**Modalidad:** Mecanismo nativo o biblioteca real con fixtures. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Traza el diccionario de estado, adiciones y whiteout; observa por separado bytes de la capa anterior y vista combinada. Lee la función demo y la clase de prueba Capas en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/capas.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Capas -q
~~~

Salida real:

~~~text
{'estado': ['estado.txt'], 'valor': 'v2', 'bytes_en_capa_anterior': True}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.002s

OK
~~~

## Control negativo y variación

Cambia el valor de estado de fixture; un whiteout no vacío o miembro de más de 128 bytes se rechaza. No extraigas tar. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
