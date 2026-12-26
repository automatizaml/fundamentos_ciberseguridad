# Laboratorio 26 — medicion

[Índice](../README.md) · [Código](../codigo/medicion.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [07](../07-metricas.md), [34](../34-deteccion-codigo.md), [35](../35-evaluacion.md), [45](../45-tabletop.md).

## Comprender

ID de episodio único, unknown separado y denominador None.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/medicion.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Medicion -q
~~~

Salida observada:

~~~text
{'tp': 1, 'fp': 1, 'tn': 1, 'fn': 1, 'unknown': 1, 'precision': 0.5, 'recall': 0.5}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Agrega episodio sin truth y duplicado, revisa precisión y excepción.

Métodos ejecutados: test_matrix, test_unknown, test_precision, test_recall, test_empty, test_duplicates. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
