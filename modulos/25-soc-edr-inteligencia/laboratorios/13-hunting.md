# Laboratorio 13 — hunting

[Índice](../README.md) · [Código](../codigo/hunting.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Mecanismo local y perfil de aula. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [18](../18-hunting.md), [19](../19-kql.md).

## Comprender

SQLite in memory, query parametrizada por tenant y límites de intervalo.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/hunting.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Hunting -q
~~~

Salida observada:

~~~text
{'a': [('document_read', 'denied', 1), ('permission_change', 'unapproved', 1)], 'b': [('document_read', 'success', 1), ('permission_change', 'approved', 1)], 'missing': []}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK
~~~

## Variación propia

Cambia tenant y ventana, verifica resultados. No probar DB ni KQL externo.

Métodos ejecutados: test_a, test_b, test_missing, test_bound, test_window. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
