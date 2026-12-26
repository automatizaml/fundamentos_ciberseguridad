# Laboratorio 07 — sensor

[Índice](../README.md) · [Código](../codigo/sensor.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [09](../09-cobertura.md), [10](../10-endpoint.md), [11](../11-sensor.md), [15](../15-inventario.md), [44](../44-arquitectura.md).

## Comprender

Evalúa heartbeat primero, policy drift, canario; futuro rechaza.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/sensor.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Sensor -q
~~~

Salida observada:

~~~text
{'healthy': 'OK', 'blind': 'BLIND', 'drift': 'POLICY_DRIFT'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Heartbeat fresco y canario antiguo, luego versión distinta. Diferencia BLIND de OFFLINE.

Métodos ejecutados: test_healthy, test_blind, test_drift, test_offline, test_future. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
