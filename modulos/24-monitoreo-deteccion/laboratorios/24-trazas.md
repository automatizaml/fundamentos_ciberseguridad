# Laboratorio 24 — trazas

[Índice](../README.md) · [Código](../codigo/trazas.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [32](../32-trazas.md), [44](../44-deepquery.md).

## Comprender el programa

Índice IDs, recorre parents y comprueba ciclo/trace y duración; no calcula critical path.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/trazas.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Trazas -q
~~~

Salida observada:

~~~text
{'duration_ms': 120, 'spans': 3}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Cambia parent a inexistente o forma ciclo; rechaza. Dibuja spans paralelos, no sumes duraciones.

Métodos ejecutados: test_duration, test_parallel, test_orphan, test_cycle, test_trace, test_duration_bad. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
