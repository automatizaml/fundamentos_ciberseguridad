# Laboratorio 14 — agrupacion

[Índice](../README.md) · [Código](../codigo/agrupacion.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [17](../17-xdr.md), [19](../19-kql.md), [20](../20-agrupacion.md).

## Comprender

Identidad source+id, comparación dict, agrupación scope y conflicto.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/agrupacion.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Agrupacion -q
~~~

Salida observada:

~~~text
{'ta|h1|policy': ['1', '2'], 'tb|h1|policy': ['3']}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Reenvía evento exacto y otro mismo ID distinto payload; controla duplicado y error.

Métodos ejecutados: test_count, test_dedup, test_tenant, test_conflict, test_empty. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
