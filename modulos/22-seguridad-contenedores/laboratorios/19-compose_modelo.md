# Laboratorio 19 — Compose modelo

[Índice](../README.md) · Lecciones: [25](../25-compose.md), [26](../26-yaml.md) · [Código](../codigo/compose_modelo.py)

**Modalidad:** Mecanismo nativo o biblioteca real con fixtures. Datos sintéticos y usuario sin privilegios; no cambiar el host ni conectar a servicios/registry.

## Comprender y predecir

Estudia loader con constructor único, scan de tokens y comparación tipo/valor por campo. Lee la función demo y la clase de prueba Compose en [regresión](../tests/test_container22.py). Antes de ejecutar escribe qué resultado esperas y qué no mide.

## Ejecutar

Desde el directorio del módulo:

~~~bash
python3 -B codigo/compose_modelo.py
python3 -B -m unittest discover -s tests -p test_container22.py -k Compose -q
~~~

Salida real:

~~~text
{'perfil': [], 'privileged': ['privileged', 'read_only']}
~~~

Resultado de pruebas:

~~~text
----------------------------------------------------------------------
Ran 9 tests in 0.019s

OK
~~~

## Control negativo y variación

Clave duplicada, tag, alias, interpolación y privileged rechazados. No usar YAML no confiable o activar archivo. Trabaja en copia del fixture y repite la condición. No introducir entradas, archivos, credenciales ni comandos no previstos. Si falta herramienta, registrar NO_EJECUTADO.

## Entregable y recuperación

Fecha UTC, herramienta/versión, alcance, parámetro, positivo, negativo, resultado, limitación y siguiente paso. Los temporales se eliminan al salir del programa; no hay daemon o recursos Docker que limpiar. No confundir resultado local con política efectiva del host; identifica el criterio de staging que falta.
