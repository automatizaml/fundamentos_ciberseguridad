# Laboratorio 23 — vuln

[Índice](../README.md) · [Código](../codigo/vuln.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [31](../31-kev.md), [32](../32-epss.md), [43](../43-odoo.md).

## Comprender

Prioridad heurística aplicabilidad, KEV/exposición, criticidad y EPSS/CVSS.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/vuln.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Vuln -q
~~~

Salida observada:

~~~text
{'kev': 'URGENT_REVIEW', 'unconfirmed': 'VERIFY_INVENTORY', 'critical': 'HIGH_REVIEW'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Varia afectación confirmada con KEV True; no equivale no vulnerable.

Métodos ejecutados: test_kev, test_unconfirmed, test_critical, test_epss, test_invalid. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
