# Laboratorio 15 — hipotesis

[Índice](../README.md) · [Código](../codigo/hipotesis.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [17](../17-xdr.md), [18](../18-hunting.md), [21](../21-investigacion.md).

## Comprender

Contradicción precede a incomplete, soporte no se llama confirmado.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/hipotesis.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Hipotesis -q
~~~

Salida observada:

~~~text
{'incomplete': 'INCOMPLETE', 'conflict': 'REVIEW_CONTRADICTION', 'supported': 'SUPPORTED_NOT_CONFIRMED'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Agrega UNKNOWN y CONTRADICT a soporte, argumenta siguiente evidencia.

Métodos ejecutados: test_incomplete, test_conflict, test_supported, test_unknown, test_invalid. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
