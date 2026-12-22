# Laboratorio 27 — flujo

[Índice](../README.md) · [Código](../codigo/flujo.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [38](../38-red-deteccion.md), [44](../44-deepquery.md).

## Comprender el programa

Matriz tuplas src,dst,port, sólo REVIEW vs EXPECTED; no red.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/flujo.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Flujo -q
~~~

Salida observada:

~~~text
[{'id': 'f1', 'status': 'EXPECTED'}, {'id': 'f2', 'status': 'REVIEW'}]
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
~~~

## Variación propia

Invierte dirección o puerto, registra revisión; compara autorización aplicación.

Métodos ejecutados: test_expected, test_unexpected, test_direction, test_port. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
