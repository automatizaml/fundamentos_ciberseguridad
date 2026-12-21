# Laboratorio 23 — plan

[Índice](../README.md) · [Código](../codigo/plan.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Modelo didáctico local. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Infraestructura como código: declarativo, plan, apply y fronteras. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [26](../26-iac.md), [45](../45-iac-taller.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/plan.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Plan -q
~~~

Salida observada:

~~~text
{'bueno': [], 'bloquear': ['cifrado_o_desconocido', 'destruccion', 'publico_o_desconocido']}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.001s

OK
~~~

## Variaciones y controles

- **test_good**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_destroy**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_public**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_missing**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_duplicate**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_quota**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
