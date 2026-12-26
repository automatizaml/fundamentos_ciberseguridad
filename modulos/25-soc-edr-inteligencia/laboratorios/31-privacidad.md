# Laboratorio 31 — privacidad

[Índice](../README.md) · [Código](../codigo/privacidad.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [40](../40-privacidad.md), [41](../41-firmatraza.md), [42](../42-deepquery.md).

## Comprender

Lista positiva de campos, excluye campos extra; no valida valores.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/privacidad.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Privacidad -q
~~~

Salida observada:

~~~text
{'fields': ['asset_ref', 'category', 'id', 'outcome', 'source', 'tenant_ref', 'time'], 'document_excluded': True, 'subject_excluded': True}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Agrega document/subject y token ficticios, verifica ausentes.

Métodos ejecutados: test_document, test_subject, test_fields, test_missing, test_no_extra. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
