# Laboratorio 19 — cardinalidad

[Índice](../README.md) · [Código](../codigo/cardinalidad.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [21](../21-promql-avanzado.md), [23](../23-cardinalidad.md), [29](../29-loki.md).

## Comprender el programa

Producto cartesiano máximo y set de tuplas observado.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/cardinalidad.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Cardinalidad -q
~~~

Salida observada:

~~~text
{'bounded': 1, 'unbounded': 100, 'product': 12}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK
~~~

## Variación propia

Agrega dimensión request con 100 valores, compara 1 vs 100; extrapola histogramas.

Métodos ejecutados: test_product, test_bounded, test_unbounded, test_duplicate, test_empty. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
