# Laboratorio 04 — cola

[Índice](../README.md) · [Código](../codigo/cola.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Mecanismo local y perfil de aula. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [04](../04-workflow.md), [06](../06-cola.md).

## Comprender

PK, dos conexiones a DB temporal, BEGIN IMMEDIATE, orden prioridad/seq/id, UPDATE condicionado, COMMIT.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/cola.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Cola -q
~~~

Salida observada:

~~~text
{'duplicate_accepted': False, 'first': 'urgent', 'second': 'low', 'empty': None}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.005s

OK
~~~

## Variación propia

Agrega dos casos misma prioridad con secuencia inversa; confirma FIFO. Prueba ID repetido.

Métodos ejecutados: test_priority, test_claim, test_empty, test_duplicate, test_fifo, test_invalid. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
