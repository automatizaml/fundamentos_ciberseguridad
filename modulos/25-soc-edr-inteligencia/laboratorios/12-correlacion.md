# Laboratorio 12 — correlacion

[Índice](../README.md) · [Código](../codigo/correlacion.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [17](../17-xdr.md), [41](../41-firmatraza.md), [42](../42-deepquery.md).

## Comprender

Exige tenant+session+actor iguales, source distinto y ventana temporal.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/correlacion.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Correlacion -q
~~~

Salida observada:

~~~text
{'correlated': True, 'other_tenant': False, 'wrong_order': False, 'late': False}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Cambia sólo tenant o sesión; no correlaciona incluso misma hora.

Métodos ejecutados: test_match, test_tenant, test_order, test_late, test_session, test_source. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
