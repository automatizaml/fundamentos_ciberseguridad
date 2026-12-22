# Laboratorio 18 — histograma

[Índice](../README.md) · [Código](../codigo/histograma.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [18](../18-metricas.md), [22](../22-histogramas.md), [25](../25-sli-slo.md).

## Comprender el programa

Buckets acumulados y rango q×count; interpola finito, no extrapola +Inf.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/histograma.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Histograma -q
~~~

Salida observada:

~~~text
{'buckets': [('0.1', 2), ('0.2', 4), ('0.5', 5), ('inf', 5)], 'p80': 0.2}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Cambia límites en torno .2 y observa estimación; q en cola infinita devuelve None.

Métodos ejecutados: test_cumulative, test_p80, test_infinite_tail, test_unsorted, test_no_samples, test_nonmonotone. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
