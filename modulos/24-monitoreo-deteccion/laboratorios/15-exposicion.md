# Laboratorio 15 — exposicion

[Índice](../README.md) · [Código](../codigo/exposicion.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Mecanismo local y perfil de aula. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [18](../18-metricas.md), [19](../19-scrape.md), [46](../46-implementacion.md).

## Comprender el programa

Genera HELP/TYPE y dos muestras, parser regex exacto y detección duplicate/missing.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/exposicion.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Exposicion -q
~~~

Salida observada:

~~~text
{'text': '# HELP aula_requests_total Solicitudes ficticias\n# TYPE aula_requests_total counter\naula_requests_total{outcome="success"} 97\naula_requests_total{outcome="error"} 3\n', 'samples': {'success': 97, 'error': 3}}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Prueba error>total o etiqueta fuera perfil. Explica por qué parsing local no scrape.

Métodos ejecutados: test_roundtrip, test_bad_count, test_missing, test_duplicate, test_newline. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
