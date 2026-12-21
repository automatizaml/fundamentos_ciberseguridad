# Laboratorio 27 — Git aula

[Índice](../README.md) · Lecciones: [37](../37-git.md) · [Código](../codigo/git_aula.py)

**Modalidad:** Mecanismo nativo o biblioteca real con fixtures. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Repo temporal aislado, identidad fija, HEAD, parent y status. Lee la función demo y la clase de prueba Git en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/git_aula.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Git -q
~~~

Salida real:

~~~text
{'sha_40': True, 'cambio': True, 'padre': True, 'limpio': True}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.027s

OK
~~~

## Control negativo y variación

Dos commits de contenido distinto producen SHA distintos; no prueba revisión ni firma. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
