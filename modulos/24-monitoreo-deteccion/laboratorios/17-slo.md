# Laboratorio 17 — slo

[Índice](../README.md) · [Código](../codigo/slo.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [21](../21-promql-avanzado.md), [25](../25-sli-slo.md), [28](../28-grafana.md), [44](../44-deepquery.md).

## Comprender el programa

SLI, burn y decisión multiventana; total cero None.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/slo.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Slo -q
~~~

Salida observada:

~~~text
{'sli': 0.99, 'burn': 10.0, 'alerta': 'FIRING', 'no_data': 'UNKNOWN'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 7 tests in 0.000s

OK
~~~

## Variación propia

Cambia target a .995, mantén 1% error, calcula burn 2 y compara umbral 6.

Métodos ejecutados: test_sli, test_burn, test_zero, test_two, test_one, test_unknown, test_bad. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
