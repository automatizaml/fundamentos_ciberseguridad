# Laboratorio 16 — evidencia

[Índice](../README.md) · [Código](../codigo/evidencia.py) · [Pruebas](../tests/test_soc25.py)

**Modalidad:** Mecanismo local y perfil de aula. Sin privilegios, red, agentes, datos reales ni acciones en equipos.

Lecciones: [14](../14-archivo.md), [21](../21-investigacion.md), [22](../22-evidencia.md).

## Comprender

Archivo temporal de bytes propios y manifest SHA256/length, comparación exacta.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde la raíz del módulo

~~~bash
python3 -B codigo/evidencia.py
python3 -B -m unittest discover -s tests -p test_soc25.py -k Evidencia -q
~~~

Salida observada:

~~~text
{'intact': True, 'changed': False, 'manifest': '{"length": 11, "name": "event.txt", "sha256": "f6ef7232ff38f10217a883aa3b3c2fc958e10ce895a176a9085955c1a9d2b50e"}'}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK
~~~

## Variación propia

Modifica un byte y verifica rechazo. ¿Qué si también modificaran manifiesto?

Métodos ejecutados: test_intact, test_changed, test_length, test_name, test_empty. Comandos individuales en anexo B.

## Aceptación

Predicción, evidencia local, prueba positiva/negativa, limitaciones y criterio de escalamiento. [Staging](../anexos/E-staging.md) queda pendiente.
