# Laboratorio 12 — Puertos

[Índice](../README.md) · Lecciones: [16](../16-publicacion.md) · [Código](../codigo/puertos.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Compara dirección loopback vs unspecified v4/v6 con publicación y target. Lee la función demo y la clase de prueba Puertos en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/puertos.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Puertos -q
~~~

Salida real:

~~~text
{'local': 'LOOPBACK', 'v4': 'TODAS_INTERFACES', 'v6': 'TODAS_INTERFACES'}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Control negativo y variación

Puerto cero o llave faltante exige REVISAR; no abras ningún puerto. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
