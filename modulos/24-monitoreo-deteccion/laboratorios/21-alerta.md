# Laboratorio 21 — alerta

[Índice](../README.md) · [Código](../codigo/alerta.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [26](../26-reglas.md), [28](../28-grafana.md).

## Comprender el programa

Máquina de estados por reloj creciente; hold desde primera condición, false/None reset.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/alerta.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Alerta -q
~~~

Salida observada:

~~~text
['PENDING', 'PENDING', 'FIRING', 'NO_DATA', 'PENDING', 'FIRING', 'INACTIVE']
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Inserta False antes del hold y verifica reinicio; missing no healthy.

Métodos ejecutados: test_pending, test_fire, test_reset, test_no_data, test_recover, test_clock. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
