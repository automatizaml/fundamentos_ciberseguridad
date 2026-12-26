# Laboratorio 27 — decision

[Índice](../README.md) · [Código](../codigo/decision.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [03](../03-roles.md), [36](../36-decisiones.md), [41](../41-firmatraza.md).

## Comprender

Scope, confidence, continuidad, aprobación. Return propuesta exclusivamente.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/decision.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Decision -q
~~~

Salida observada:

~~~text
{'uncertain': 'COLLECT_MORE', 'critical': 'ESCALATE_CONTINUITY', 'review': 'REQUEST_APPROVAL', 'approved': 'PROPOSAL_ONLY'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Crea caso crítico sin continuidad y baja confianza; explica quién decide.

Métodos ejecutados: test_uncertain, test_critical, test_review, test_approved, test_scope. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
