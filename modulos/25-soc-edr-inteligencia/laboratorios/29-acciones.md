# Laboratorio 29 — acciones

[Índice](../README.md) · [Código](../codigo/acciones.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Mecanismo local y perfil de aula. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [04](../04-workflow.md), [37](../37-soar.md), [38](../38-ledger.md), [46](../46-integrador.md).

## Comprender

Ledger SQLite con compare-and-swap de version y estado; transición permitida.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/acciones.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Acciones -q
~~~

Salida observada:

~~~text
{'steps': ['UPDATED', 'STALE', 'UPDATED', 'UPDATED'], 'final': (4, 'REVIEWED')}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK
~~~

## Variación propia

Repite expected version1 después de aprobar; STALE. Prueba skip.

Métodos ejecutados: test_update, test_final, test_skip, test_stale, test_empty. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
