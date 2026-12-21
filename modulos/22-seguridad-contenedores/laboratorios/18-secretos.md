# Laboratorio 18 — Secretos

[Índice](../README.md) · Lecciones: [24](../24-secretos.md) · [Código](../codigo/secretos.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Comprueba identidad y versión de referencia, no valor. Lee la función demo y la clase de prueba Secretos en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/secretos.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Secretos -q
~~~

Salida real:

~~~text
{'actual': True, 'antigua': False, 'cruzada': False}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
~~~

## Control negativo y variación

v1 revocada y actor worker no reciben firma-db; probar None/actor ausente. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
