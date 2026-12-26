# Laboratorio 24 — tiempo

[Índice](../README.md) · [Código](../codigo/tiempo.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [18](../18-hunting.md), [33](../33-retrohunt.md).

## Comprender

Ventana medio abierta start≤t<now.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/tiempo.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Tiempo -q
~~~

Salida observada:

~~~text
{'selected': ['edge', 'in']}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Evento exacto en límite izquierdo entra, derecho no. No usar time actual.

Métodos ejecutados: test_window, test_left, test_right, test_empty, test_invalid. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
