# Laboratorio 28 — soar

[Índice](../README.md) · [Código](../codigo/soar.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [36](../36-decisiones.md), [37](../37-soar.md), [42](../42-deepquery.md).

## Comprender

Simulador memoria, aprobador distinto, scope, expiry, rollback y replay.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/soar.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Soar -q
~~~

Salida observada:

~~~text
{'allowed': 'RECORDED_DRY_RUN', 'replay': 'DUPLICATE', 'bad': 'DENY_APPROVAL'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Reenvía id y usa expiry exacta; nunca acciones reales.

Métodos ejecutados: test_allowed, test_replay, test_dual, test_expiry, test_scope, test_rollback. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
