# Laboratorio 01 — backlog

[Índice](../README.md) · [Código](../codigo/backlog.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [02](../02-modelos.md), [07](../07-metricas.md), [08](../08-capacidad.md), [44](../44-arquitectura.md).

## Comprender

B(t+1)=max(0,B+a-c), no modela turnos complejos.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/backlog.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Backlog -q
~~~

Salida observada:

~~~text
{'series': [11, 15, 14], 'recovery': [6, 1, 0]}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Aumenta entradas y calcula días para drenar cola; compara capacidad.

Métodos ejecutados: test_series, test_recovery, test_floor, test_mismatch, test_negative. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
