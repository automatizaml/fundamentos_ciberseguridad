# Laboratorio 11 — baseline

[Índice](../README.md) · [Código](../codigo/baseline.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [10](../10-endpoint.md), [15](../15-inventario.md), [31](../31-kev.md), [43](../43-odoo.md).

## Comprender

Diferencia de claves y valores esperados/observados.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/baseline.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Baseline -q
~~~

Salida observada:

~~~text
{'missing': ['agent'], 'extra': ['helper'], 'changed': ['api']}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Cambia versión, retira agente y agrega servicio; clasifica tres diferencias.

Métodos ejecutados: test_missing, test_extra, test_changed, test_equal, test_empty. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
