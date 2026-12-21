# Laboratorio 02 — Runtime

[Índice](../README.md) · Lecciones: [02](../02-arquitectura.md), [12](../12-capabilities.md), [13](../13-seccomp-mac.md), [27](../27-compose-hardening.md) · [Código](../codigo/runtime.py)

**Modalidad:** Modelo de política/decisión. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Explica qué condición evalúa cada UID/GID, NNP, rootfs, caps, namespace y seccomp. Lee la función demo y la clase de prueba Runtime en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/runtime.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Runtime -q
~~~

Salida real:

~~~text
{'base': [], 'rechazado': ['privileged', 'uid']}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 7 tests in 0.000s

OK
~~~

## Control negativo y variación

Compara perfil base con UID 0 y privileged true; no ejecutar perfil mutado. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
