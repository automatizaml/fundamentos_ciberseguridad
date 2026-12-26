# Laboratorio 08 — procesos

[Índice](../README.md) · [Código](../codigo/procesos.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [10](../10-endpoint.md), [12](../12-procesos.md).

## Comprender

Clave host+boot+id, índice y recorrido parent con detección de ciclo.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/procesos.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Procesos -q
~~~

Salida observada:

~~~text
{'lineage': {'chain': ['helper', 'worker', 'service'], 'complete': True}, 'missing': {'chain': ['helper', 'worker'], 'complete': False}, 'other_boot': {'chain': [], 'complete': False}}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Elimina p1, cambia boot y crea ciclo en copia. No identificar por PID.

Métodos ejecutados: test_chain, test_missing, test_boot, test_duplicate, test_cycle, test_time. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
