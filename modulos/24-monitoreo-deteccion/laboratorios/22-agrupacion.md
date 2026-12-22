# Laboratorio 22 — agrupacion

[Índice](../README.md) · [Código](../codigo/agrupacion.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [27](../27-alertmanager.md).

## Comprender el programa

Agrupa e inhibe sólo mismo env/service, mantiene lista suprimidos.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/agrupacion.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Agrupacion -q
~~~

Salida observada:

~~~text
{'groups': {'prod|api': ['1'], 'dev|api': ['3']}, 'suppressed': ['2']}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Añade latencia de otro servicio y mantenimiento acotado, comprueba que no se inhiba entorno ajeno.

Métodos ejecutados: test_suppressed, test_other_env, test_root, test_maintenance, test_empty. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
