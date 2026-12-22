# Laboratorio 12 — nginx

[Índice](../README.md) · [Código](../codigo/nginx.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [14](../14-nginx.md).

## Comprender el programa

parse valida ruta plantilla, clase status, segundos finitos y nullable upstream; no parse nativo Nginx.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/nginx.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Nginx -q
~~~

Salida observada:

~~~text
{'route': '/query', 'class': '5xx', 'total_ms': 900.0, 'upstream_ms': 800.0}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Sustituye 504 por 403, upstream null y luego NaN. No interpretar 403 como 5xx.

Métodos ejecutados: test_status, test_ms, test_upstream, test_null, test_raw_route, test_nan. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
