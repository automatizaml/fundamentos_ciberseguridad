# Laboratorio 05 — syslog

[Índice](../README.md) · [Código](../codigo/syslog.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [06](../06-syslog.md).

## Comprender el programa

Regex de cabecera limitada; PRI se divide en cociente facility y residuo severity.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/syslog.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Syslog -q
~~~

Salida observada:

~~~text
{'facility': 4, 'severity': 2, 'time': '2026-12-22T10:00:00Z', 'host': 'aula-host', 'app': 'auth', 'pid': '42', 'msgid': 'ID47', 'message': 'login denied'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Calcula PRI 13 y sustituye en LINE; cambia PRI a 192 y comprueba rechazo.

Métodos ejecutados: test_facility, test_severity, test_bad_pri, test_newline, test_sd. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
