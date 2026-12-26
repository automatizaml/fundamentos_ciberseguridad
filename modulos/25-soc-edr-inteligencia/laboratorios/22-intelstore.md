# Laboratorio 22 — intelstore

[Índice](../README.md) · [Código](../codigo/intelstore.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Mecanismo local y perfil de aula. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [25](../25-confianza.md), [28](../28-taxii.md), [29](../29-almacenamiento.md).

## Comprender

PK id+versión, conflicto y select máxima versión.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/intelstore.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Intelstore -q
~~~

Salida observada:

~~~text
{'all_latest': [('a', 2, 1), ('b', 1, 0)], 'active': ['b']}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK
~~~

## Variación propia

Inserta v2 revoked antes de v1 active; v1 tardía no revive.

Métodos ejecutados: test_active, test_latest, test_conflict, test_older, test_invalid. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
