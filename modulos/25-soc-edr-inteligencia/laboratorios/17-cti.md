# Laboratorio 17 — cti

[Índice](../README.md) · [Código](../codigo/cti.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [23](../23-cti.md), [25](../25-confianza.md), [30](../30-misp.md), [46](../46-integrador.md).

## Comprender

Conflicto, scope, freshness, fuente primaria y corroboración.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/cti.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Cti -q
~~~

Salida observada:

~~~text
{'confirmed_source': 'CORROBORATED', 'lead': 'LEAD_ONLY', 'stale': 'STALE', 'conflict': 'CONFLICT_REVIEW'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Mantén source primaria y quita freshness; no activa automáticamente.

Métodos ejecutados: test_corroborated, test_lead, test_stale, test_conflict, test_scope. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
