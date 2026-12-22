# Laboratorio 29 — evaluacion

[Índice](../README.md) · [Código](../codigo/evaluacion.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [33](../33-siem.md), [40](../40-evaluacion.md), [48](../48-integrador.md).

## Comprender el programa

TP/FP/FN/TN por pares booleanos y denominador opcional.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/evaluacion.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Evaluacion -q
~~~

Salida observada:

~~~text
{'tp': 1, 'fp': 1, 'fn': 1, 'tn': 2, 'precision': 0.5, 'recall': 0.5, 'fpr': 0.3333333333333333}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Cambia dos predicciones; calcula precision/recall, caso sin positivos devuelve None.

Métodos ejecutados: test_matrix, test_precision, test_recall, test_fpr, test_zero, test_length. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
