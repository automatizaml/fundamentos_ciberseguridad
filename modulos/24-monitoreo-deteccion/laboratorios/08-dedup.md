# Laboratorio 08 — dedup

[Índice](../README.md) · [Código](../codigo/dedup.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Mecanismo local y perfil de aula. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [10](../10-deduplicacion.md), [31](../31-alloy.md), [37](../37-deteccion-auth.md).

## Comprender el programa

Hash de JSON ordenado y clave compuesta separan replay, conflicto y fuentes.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/dedup.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Dedup -q
~~~

Salida observada:

~~~text
['NEW', 'DUPLICATE', 'CONFLICT', 'NEW']
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Intercambia orden de claves; prueba mismo ID con otro source y payload distinto, estima TTL.

Métodos ejecutados: test_new, test_duplicate, test_conflict, test_source, test_canonical. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
