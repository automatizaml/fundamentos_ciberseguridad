# Laboratorio 05 — Plataforma

[Índice](../README.md) · Lecciones: [07](../07-multiarch.md) · [Código](../codigo/plataforma.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Compara metadatos os/architecture/variant y digest seleccionado. Lee la función demo y la clase de prueba Plataforma en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/plataforma.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Plataforma -q
~~~

Salida real:

~~~text
{'amd': True, 'arm': True, 'distintos': True}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Control negativo y variación

El test de variante ausente y coincidencias duplicadas exige fallo en selección exacta. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
