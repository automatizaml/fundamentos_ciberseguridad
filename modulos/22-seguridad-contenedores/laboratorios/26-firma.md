# Laboratorio 26 — Firma

[Índice](../README.md) · Lecciones: [35](../35-firmas.md) · [Código](../codigo/firma.py)

**Modalidad:** Mecanismo nativo o biblioteca real con fixtures. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Identidad esperada/subject y firma Ed25519 sobre bytes del mensaje. No imprimir clave. Lee la función demo y la clase de prueba Firma en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/firma.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Firma -q
~~~

Salida real:

~~~text
{'firma_valida': True, 'otro_subject': False, 'alterado': False, 'bytes': 64}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.003s

OK
~~~

## Control negativo y variación

Modificar commit, otra clave, builder o digest esperado rompe validación. No Cosign. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
