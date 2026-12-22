# Laboratorio 28 — calidad

[Índice](../README.md) · [Código](../codigo/calidad.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [01](../01-observabilidad.md), [39](../39-calidad.md), [47](../47-runbook.md).

## Comprender el programa

Cuenta unique, faltantes y duplicate; freshness independiente.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/calidad.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Calidad -q
~~~

Salida observada:

~~~text
{'coverage': 0.5, 'duplicates': 1, 'missing': 2, 'fresh': True}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Añade duplicado y timestamp viejo; coverage igual/fresh puede caer según último.

Métodos ejecutados: test_coverage, test_duplicates, test_fresh, test_stale, test_no_data, test_future. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
