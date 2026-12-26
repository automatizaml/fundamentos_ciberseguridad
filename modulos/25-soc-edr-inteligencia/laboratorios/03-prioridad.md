# Laboratorio 03 — prioridad

[Índice](../README.md) · [Código](../codigo/prioridad.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [05](../05-priorizacion.md).

## Comprender

Suma ponderada ordinal 3I+2C+2A+E+4 activa; override P1. Rango cerrado.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/prioridad.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Prioridad -q
~~~

Salida observada:

~~~text
{'critical': {'score': 31, 'queue': 'P1'}, 'uncertain': {'score': 12, 'queue': 'P3'}, 'low': {'score': 3, 'queue': 'P4'}}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Mantén impacto 4 y quita señal activa; compara orden. Explica por qué no es probabilidad.

Métodos ejecutados: test_critical, test_low, test_weight, test_high, test_invalid. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
