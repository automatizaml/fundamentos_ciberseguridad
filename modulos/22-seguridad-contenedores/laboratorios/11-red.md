# Laboratorio 11 — Red

[Índice](../README.md) · Lecciones: [15](../15-red-bridge.md) · [Código](../codigo/red.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Distingue intersección de redes y autorización de la tupla origen, destino, puerto. Lee la función demo y la clase de prueba Red en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/red.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Red -q
~~~

Salida real:

~~~text
{'proxy_api': True, 'proxy_db': False, 'api_db': True, 'db_api_reachable': True, 'db_api_required': False}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK
~~~

## Control negativo y variación

db->api comparte red, no es flujo requerido; matriz de 100 subcasos no constituye filtrado real. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
