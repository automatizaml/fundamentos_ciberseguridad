# Laboratorio 20 — stix

[Índice](../README.md) · [Código](../codigo/stix.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Mecanismo local y perfil de aula. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [27](../27-stix.md).

## Comprender

Validador perfil exacto, UUID v4, UTC y regex patrón hash.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/stix.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Stix -q
~~~

Salida observada:

~~~text
{'accepted': '524507ce94c814182834e66cbea8110538f060ebc04d54f0af9b35d7730b9e65', 'profile': 'STIX subset local'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Cambia id/pattern/valid_until; no ejecutar patrones. Subconjunto no conforme general.

Métodos ejecutados: test_fixture, test_type, test_pattern, test_time, test_id, test_extra. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
