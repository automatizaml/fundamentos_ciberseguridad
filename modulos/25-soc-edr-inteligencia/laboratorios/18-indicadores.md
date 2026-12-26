# Laboratorio 18 — indicadores

[Índice](../README.md) · [Código](../codigo/indicadores.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Mecanismo local y perfil de aula. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [23](../23-cti.md), [24](../24-indicadores.md), [27](../27-stix.md), [33](../33-retrohunt.md).

## Comprender

Canonicalización cerrada, ipaddress, rango half-open, revoked y equality.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/indicadores.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Indicadores -q
~~~

Salida observada:

~~~text
{'match': True, 'expired': False, 'revoked': False}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Mueve now a valid_until; compara dominio con punto final y distinto tipo.

Métodos ejecutados: test_match, test_expired, test_revoked, test_ip, test_bad_hash, test_domain. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
