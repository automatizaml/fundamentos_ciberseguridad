# Laboratorio 07 — spool

[Índice](../README.md) · [Código](../codigo/spool.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Mecanismo local y perfil de aula. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [02](../02-arquitectura.md), [09](../09-entrega.md), [31](../31-alloy.md).

## Comprender el programa

SQLite PRIMARY KEY, transacción, límite, ACK y reopen. El lote pendiente es lectura ordenada de rowid.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/spool.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Spool -q
~~~

Salida observada:

~~~text
{'full': 'FULL', 'replay': [('a', 'uno'), ('b', 'dos')], 'ack': True, 'restante': [('b', 'dos')]}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 7 tests in 0.005s

OK
~~~

## Variación propia

En copia crea límite 1, intenta 2 IDs, ACK y vuelve a insertar; comprueba FULL luego ACCEPT. Un solo escritor.

Métodos ejecutados: test_accept, test_duplicate, test_conflict, test_full, test_ack, test_ack_missing, test_reopen. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
