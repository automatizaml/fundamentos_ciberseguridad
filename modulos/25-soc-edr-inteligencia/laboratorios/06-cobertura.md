# Laboratorio 06 — cobertura

[Índice](../README.md) · [Código](../codigo/cobertura.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [01](../01-soc.md), [02](../02-modelos.md), [09](../09-cobertura.md), [11](../11-sensor.md), [16](../16-herramientas.md), [44](../44-arquitectura.md).

## Comprender

Test secuencial aplicabilidad, telemetría, parser, ambos tests, dueño.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/cobertura.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Cobertura -q
~~~

Salida observada:

~~~text
{'ready': 'VERIFIED_FIXTURE', 'incomplete': 'UNTESTED', 'blind': 'NO_TELEMETRY'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Pon negativo False y dueño True: UNTESTED. Fuente False: NO_TELEMETRY.

Métodos ejecutados: test_ready, test_blind, test_untested, test_parser, test_owner, test_na. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
