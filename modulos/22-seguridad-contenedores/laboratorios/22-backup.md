# Laboratorio 22 — Backup

[Índice](../README.md) · Lecciones: [30](../30-backup.md), [45](../45-odoo.md) · [Código](../codigo/backup.py)

**Modalidad:** Mecanismo nativo o biblioteca real con fixtures. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Tar de dos miembros, valida todo antes de escritura exclusiva y verifica digest. Lee la función demo y la clase de prueba Backup en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/backup.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Backup -q
~~~

Salida real:

~~~text
{'restore': True, 'hashes': True, 'miembros': 2, 'segunda_rechazada': True}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.003s

OK
~~~

## Control negativo y variación

Contenido extraño, miembro ausente o symlink rechaza; segunda restauración no sobrescribe. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
