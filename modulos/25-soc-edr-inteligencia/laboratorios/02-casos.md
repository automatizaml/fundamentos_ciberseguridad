# Laboratorio 02 — casos

[Índice](../README.md) · [Código](../codigo/casos.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [01](../01-soc.md), [03](../03-roles.md), [04](../04-workflow.md), [38](../38-ledger.md), [45](../45-tabletop.md).

## Comprender

TRANS define aristas; transition comprueba primero arista y después evidencia/revisor en cierre y descarte. No persiste ni autentica.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/casos.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Casos -q
~~~

Salida observada:

~~~text
{'triage': 'TRIAGE', 'skip': 'INVALID_TRANSITION', 'missing': 'REVIEW_REQUIRED', 'closed': 'CLOSED'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Intenta NEW→CLOSED y RESOLVED→CLOSED sin revisor. Luego reabre CLOSED→INVESTIGATING.

Métodos ejecutados: test_triage, test_skip, test_evidence, test_dual, test_closed, test_reopen. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
