# Laboratorio 17 — Cache

[Índice](../README.md) · Lecciones: [23](../23-buildkit.md) · [Código](../codigo/cache.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

La clave depende de padre, instrucción, inputs y plataforma. Lee la función demo y la clase de prueba Cache en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/cache.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Cache -q
~~~

Salida real:

~~~text
{'igual': True, 'cambio_codigo': True, 'otra_plataforma': True}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Control negativo y variación

Cambiar plataforma/código/padre altera digest, reordenar claves conserva serialización; no BuildKit real. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
