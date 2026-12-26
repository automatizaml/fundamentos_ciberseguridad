# Laboratorio 21 — taxii

[Índice](../README.md) · [Código](../codigo/taxii.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [28](../28-taxii.md).

## Comprender

Cursor simulado, seen, limit, id+modified y conflict.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/taxii.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Taxii -q
~~~

Salida observada:

~~~text
{'versions': 2, 'last': 't2'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Introduce página que apunta a start o more sin next; aborta.

Métodos ejecutados: test_versions, test_last, test_cycle, test_limit, test_conflict. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
