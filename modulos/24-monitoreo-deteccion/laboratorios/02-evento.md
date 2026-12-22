# Laboratorio 02 — evento

[Índice](../README.md) · [Código](../codigo/evento.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Mecanismo local y perfil de aula. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [01](../01-observabilidad.md), [03](../03-eventos.md), [05](../05-journald.md), [32](../32-trazas.md).

## Comprender el programa

validate exige conjunto exacto, dominios cerrados y parse_time UTC. serialize usa orden estable de claves.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/evento.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Evento -q
~~~

Salida observada:

~~~text
{'evento': '{"action":"document.read","actor":"actor-a","event_id":"evt-1","event_time":"2026-12-22T10:00:00Z","ingest_time":"2026-12-22T10:00:02Z","outcome":"denied","source":"api","tenant":"tenant-a","trace_id":"trace-a"}', 'latencia_seg': 2.0}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 7 tests in 0.000s

OK
~~~

## Variación propia

Introduce salto de línea o campo inesperado, comprueba ValueError. ¿Qué ocurre si ingest_time es anterior? Se requiere criterio de reloj, no rechazar automáticamente.

Métodos ejecutados: test_valid, test_json, test_extra, test_missing, test_outcome, test_newline, test_timezone. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
