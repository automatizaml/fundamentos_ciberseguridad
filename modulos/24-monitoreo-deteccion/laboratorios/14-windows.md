# Laboratorio 14 — windows

[Índice](../README.md) · [Código](../codigo/windows.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [12](../12-linux-audit.md), [16](../16-windows.md).

## Comprender el programa

Provider y event_id son claves de semántica; mapeo cerrado a tres eventos.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/windows.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Windows -q
~~~

Salida observada:

~~~text
{'source': 'windows-security', 'kind': 'logon_failure', 'host': 'lab-win', 'record': 12}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Cambia provider manteniendo 4625, resultado rechazado. ¿Por qué id no prueba fuente?

Métodos ejecutados: test_success, test_failure, test_cleared, test_provider, test_unknown. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
