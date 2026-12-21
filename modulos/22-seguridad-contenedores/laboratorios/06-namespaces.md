# Laboratorio 06 — Namespaces

[Índice](../README.md) · Lecciones: [08](../08-namespaces.md) · [Código](../codigo/namespaces.py)

**Modalidad:** Mecanismo nativo o biblioteca real con fixtures. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Verifica siete tipos de enlaces de /proc/self y que el UID propio se encuentra dentro de un rango. Lee la función demo y la clase de prueba Namespaces en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/namespaces.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Namespaces -q
~~~

Salida real:

~~~text
{'tipos': {'mnt': True, 'pid': True, 'net': True, 'user': True, 'ipc': True, 'uts': True, 'cgroup': True}, 'uid_propio_mapeado': True, 'lineas_mapa': 1}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
~~~

## Control negativo y variación

No pruebes otros procesos; si tipo no existe, registra no observado. No es evidencia de aislamiento. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
