# Laboratorio 25 — fixture_replay

[Índice](../README.md) · [Código](../codigo/fixture_replay.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [09](../09-cobertura.md), [34](../34-deteccion-codigo.md), [41](../41-firmatraza.md), [45](../45-tabletop.md).

## Comprender

Predicado cerrado tenant, kind y outcome; replay no produce acciones.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/fixture_replay.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k FixtureReplay -q
~~~

Salida observada:

~~~text
{'a': ['a'], 'b': ['c'], 'none': []}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Compara expected_deny y unexpected_allow en otro tenant, no match.

Métodos ejecutados: test_a, test_b, test_none, test_benign, test_other_kind. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
