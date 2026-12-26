# Laboratorio 05 — sla

[Índice](../README.md) · [Código](../codigo/sla.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [02](../02-modelos.md), [05](../05-priorizacion.md), [07](../07-metricas.md), [45](../45-tabletop.md).

## Comprender

elapsed comprueba orden/finidad; nearest-rank elige ceil(q*n)-1.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/sla.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Sla -q
~~~

Salida observada:

~~~text
{'detect': 12, 'ack': 5, 'contain': 30, 'p95': 50, 'empty': None}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Agrega cola larga a [2,3,5,50]. Compara mediana/p95 y caso lista vacía.

Métodos ejecutados: test_detect, test_ack, test_p95, test_empty, test_order, test_quantile. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
