# Laboratorio 10 — hashes

[Índice](../README.md) · [Código](../codigo/hashes.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Mecanismo local y perfil de aula. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [14](../14-archivo.md).

## Comprender

hashlib SHA256 sobre bytes artificiales y comparación set aprobado.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/hashes.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Hashes -q
~~~

Salida observada:

~~~text
{'hash': '524507ce94c814182834e66cbea8110538f060ebc04d54f0af9b35d7730b9e65', 'same': 'APPROVED_BYTES', 'changed': 'REVIEW_BYTES'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variación propia

Añade un byte; REVIEW_BYTES. Diferencia integridad de reputación.

Métodos ejecutados: test_length, test_same, test_changed, test_empty, test_no_approved. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
