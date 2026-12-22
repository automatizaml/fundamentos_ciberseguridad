# Laboratorio 25 — sigma

[Índice](../README.md) · [Código](../codigo/sigma.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [34](../34-wazuh.md), [35](../35-sigma.md).

## Comprender el programa

safe_load de fixture, selección AND exacta, no modifiers/conditions generales.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/sigma.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Sigma -q
~~~

Salida observada:

~~~text
{'yes': True, 'no': False}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.002s

OK
~~~

## Variación propia

Modifica condition y observa rechazo; cambia outcome y no match.

Métodos ejecutados: test_positive, test_negative, test_missing, test_condition, test_modifier. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
