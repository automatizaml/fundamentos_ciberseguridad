# Laboratorio 26 — ventana

[Índice](../README.md) · [Código](../codigo/ventana.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [33](../33-siem.md), [36](../36-correlacion.md), [38](../38-red-deteccion.md).

## Comprender el programa

Watermark máximo menos atraso permitido; bins cerrados por fin de ventana.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/ventana.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Ventana -q
~~~

Salida observada:

~~~text
{'status': ['OK', 'OK', 'OK', 'OK', 'LATE', 'OK'], 'closed': {0: 2}, 'open': {0: 2, 60: 3}}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Añade event exactamente watermark, luego uno anterior; compara OK/LATE.

Métodos ejecutados: test_ok, test_late, test_boundary, test_closed, test_empty, test_invalid. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
