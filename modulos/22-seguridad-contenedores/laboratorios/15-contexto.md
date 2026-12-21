# Laboratorio 15 — Contexto

[Índice](../README.md) · Lecciones: [20](../20-contexto.md) · [Código](../codigo/contexto.py)

**Modalidad:** Mecanismo nativo o biblioteca real con fixtures. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Calcula manifiesto por dos nombres exactos, revisa tamaño y archivo regular no symlink. Lee la función demo y la clase de prueba Contexto en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/contexto.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Contexto -q
~~~

Salida real:

~~~text
{'nombres': ['app.py', 'requirements.lock'], 'determinista': True, 'excluido': True}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK
~~~

## Control negativo y variación

Muestra rechazo de un symlink dentro del fixture y exclusión de archivo público de prueba; no usar contextos reales. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
