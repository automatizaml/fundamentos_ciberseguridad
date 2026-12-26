# Laboratorio 09 — normalizar

[Índice](../README.md) · [Código](../codigo/normalizar.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Mecanismo local y perfil de aula. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [12](../12-procesos.md), [13](../13-fuentes.md), [16](../16-herramientas.md).

## Comprender

Perfiles cerrados y provider específico, proyección a campos equivalentes.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/normalizar.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Normalizar -q
~~~

Salida observada:

~~~text
{'equal_profile': True, 'kind': 'process_start'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Cambia event_id/provider y añade campo extra; rechaza. No confundir perfiles con registros nativos.

Métodos ejecutados: test_equivalent, test_kind, test_provider, test_extra, test_missing. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
