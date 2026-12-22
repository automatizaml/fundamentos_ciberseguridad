# Laboratorio 23 — consulta

[Índice](../README.md) · [Código](../codigo/consulta.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Mecanismo local y perfil de aula. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [30](../30-logql.md).

## Comprender el programa

DB en memoria, SQL parametrizado por tenant, suma agrupada. no autentica principal.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/consulta.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Consulta -q
~~~

Salida observada:

~~~text
{'a': [('api', 1), ('auth', 1)], 'b': [], 'unknown': []}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.001s

OK
~~~

## Variación propia

Consulta tenant inexistente y tenant-b; distingue sin entradas denegadas vs sin fuente.

Métodos ejecutados: test_a, test_b, test_unknown, test_literal. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
