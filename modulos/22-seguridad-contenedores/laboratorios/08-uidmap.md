# Laboratorio 08 — Uidmap

[Índice](../README.md) · Lecciones: [10](../10-userns.md) · [Código](../codigo/uidmap.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Calcula 100000+10001=110001 y límite 165535 para rango de 65536. Lee la función demo y la clase de prueba UIDMap en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/uidmap.py
python3 -B -m unittest discover -s tests -p test_container22.py -k UIDMap -q
~~~

Salida real:

~~~text
{'root': 100000, 'app': 110001, 'ultimo': 165535, 'sin_mapa': None}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Control negativo y variación

El ID 65536 está fuera; rangos superpuestos dan None. No escribas uid_map. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
