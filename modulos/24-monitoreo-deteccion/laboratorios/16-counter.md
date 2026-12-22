# Laboratorio 16 — counter

[Índice](../README.md) · [Código](../codigo/counter.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [18](../18-metricas.md), [20](../20-promql.md).

## Comprender el programa

Calcula delta por intervalo y suma y tras reset; divide por amplitud observada.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/counter.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Counter -q
~~~

Salida observada:

~~~text
{'increase_observed': 32, 'rate_observed': 1.0666666666666667, 'resets': 1}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Añade reset y compara con delta último-primero; no equivale extrapolación rate.

Métodos ejecutados: test_rate, test_reset, test_total, test_single, test_outorder, test_nan. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
