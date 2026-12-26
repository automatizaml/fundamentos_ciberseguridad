# Laboratorio 19 — tlp

[Índice](../README.md) · [Código](../codigo/tlp.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Modelo didáctico local. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [23](../23-cti.md), [26](../26-tlp.md), [30](../30-misp.md), [40](../40-privacidad.md).

## Comprender

Modelo scope y necesidad de saber, marcado válido. No encripta ni autentica.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/tlp.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Tlp -q
~~~

Salida observada:

~~~text
{'red': False, 'strict': False, 'amber': True, 'green': False, 'clear': True}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 8 tests in 0.000s

OK
~~~

## Variación propia

AMBER+STRICT a cliente y organización, AMBER sin necesidad, GREEN público.

Métodos ejecutados: test_red, test_strict, test_amber, test_need, test_green, test_clear, test_original, test_invalid. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
