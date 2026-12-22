# Laboratorio 20 — proc

[Índice](../README.md) · [Código](../codigo/proc.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Mecanismo local y perfil de aula. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [17](../17-docker.md), [24](../24-exporters.md).

## Comprender el programa

Lee sólo proceso propio, convierte kB a bytes, compara CPU/reloj monotónico.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/proc.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Proc -q
~~~

Salida observada:

~~~text
{'rss_positive': True, 'threads_positive': True, 'monotonic_nonnegative': True, 'cpu_nonnegative': True}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
~~~

## Variación propia

Parsea string de fixture con RSS 2 kB y 2 threads; rechaza unidades inesperadas.

Métodos ejecutados: test_units, test_bad_unit, test_own, test_ignore. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
