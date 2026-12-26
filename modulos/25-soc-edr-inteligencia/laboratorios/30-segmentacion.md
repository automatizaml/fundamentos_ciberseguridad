# Laboratorio 30 — segmentacion

[Índice](../README.md) · [Código](../codigo/segmentacion.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [36](../36-decisiones.md), [39](../39-dependencias.md), [43](../43-odoo.md).

## Comprender

Intersección propuesta de retiro y dependencias críticas inventadas.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/segmentacion.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Segmentacion -q
~~~

Salida observada:

~~~text
{'bad': {'lost_required': [('api', 'db')], 'status': 'REVIEW_DEPENDENCIES'}, 'other': {'lost_required': [], 'status': 'PROPOSAL_ONLY'}}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Quita api→db y agent→manager como ficción, revisa dependencies.

Métodos ejecutados: test_dependency, test_bad, test_other, test_multiple, test_empty. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
