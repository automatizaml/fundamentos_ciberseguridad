# Laboratorio 01 — pipeline

[Índice](../README.md) · [Código](../codigo/pipeline.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Mecanismo local y perfil de aula. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [02](../02-arquitectura.md), [33](../33-siem.md), [43](../43-firmatraza.md), [48](../48-integrador.md).

## Comprender el programa

Valida, dedup, minimiza, SQLite y regla; conflicto no se sobrescribe.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/pipeline.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Pipeline -q
~~~

Salida observada:

~~~text
{'states': ['ACCEPT', 'DUPLICATE', 'CONFLICT', 'ACCEPT', 'INVALID'], 'alerts': 1, 'queued': 2, 'minimized': True}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.009s

OK
~~~

## Variación propia

Usa tres eventos, replay exacto y schema extra; distingue accepted, duplicate, invalid y alert count.

Métodos ejecutados: test_states, test_alerts, test_queue, test_minimized, test_empty. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
