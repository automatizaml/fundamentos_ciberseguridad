# Laboratorio 30 — capacidad

[Índice](../README.md) · [Código](../codigo/capacidad.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [41](../41-capacidad.md), [45](../45-odoo.md).

## Comprender el programa

Volumen EPS×bytes×segundos×días, decimal, compresión y réplicas.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/capacidad.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Capacidad -q
~~~

Salida observada:

~~~text
{'raw_gb': 129.6, 'stored_gb': 103.68}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Duplica EPS y estima storage, añade overhead por separado, no costo real.

Métodos ejecutados: test_raw, test_stored, test_zero, test_compression, test_replicas. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
