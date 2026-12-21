# Laboratorio 20 — Health

[Índice](../README.md) · Lecciones: [28](../28-salud.md) · [Código](../codigo/health.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Cuenta falsas consecutivas tras gracia, estado y reset con éxito. Lee la función demo y la clase de prueba Health en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/health.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Health -q
~~~

Salida real:

~~~text
{'estados': ['starting', 'healthy', 'healthy', 'healthy', 'unhealthy', 'healthy'], 'no_reinicia': True}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Control negativo y variación

Timeout/resultado falso repetido llega a unhealthy, pero no reinicia. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
