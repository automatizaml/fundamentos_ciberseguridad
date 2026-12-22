# Laboratorio 31 — watchdog

[Índice](../README.md) · [Código](../codigo/watchdog.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [02](../02-arquitectura.md), [19](../19-scrape.md), [26](../26-reglas.md), [39](../39-calidad.md), [42](../42-operacion.md), [45](../45-odoo.md), [47](../47-runbook.md).

## Comprender el programa

Primero salud colector, después sonda extremo a extremo, tiempo futuro inválido.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/watchdog.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Watchdog -q
~~~

Salida observada:

~~~text
{'ok': 'OK', 'collector': 'COLLECTOR_STALE', 'pipeline': 'PIPELINE_STALE'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Heartbeat fresco y probe ausente, PIPELINE_STALE; justifica monitor independiente.

Métodos ejecutados: test_ok, test_heart, test_probe, test_missing, test_future. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
