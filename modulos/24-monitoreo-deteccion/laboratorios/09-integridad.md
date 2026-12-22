# Laboratorio 09 — integridad

[Índice](../README.md) · [Código](../codigo/integridad.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Mecanismo local y perfil de aula. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [11](../11-integridad.md), [12](../12-linux-audit.md), [43](../43-firmatraza.md).

## Comprender el programa

Cada hash encadena secuencia y previo; verify compara checkpoint final confiable.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/integridad.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Integridad -q
~~~

Salida observada:

~~~text
{'intacto': True, 'truncado': False, 'reconstruido': False}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Trunca una fila y reconstruye cadena con contenido alterado; checkpoint antiguo rechaza ambas.

Métodos ejecutados: test_intact, test_truncate, test_reorder, test_alter, test_rebuild, test_empty. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
