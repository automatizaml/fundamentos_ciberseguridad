# Laboratorio 06 — federacion

[Índice](../README.md) · [Código](../codigo/federacion.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Mecanismo nativo local más modelo. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Federación OIDC de workloads: issuer, audience, subject y claims. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [08](../08-federacion.md), [39](../39-gcp.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/federacion.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Federacion -q
~~~

Salida observada:

~~~text
{'vigente': True, 'vence': False, 'audiencia': False, 'alterado': False}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 7 tests in 0.003s

OK
~~~

## Variaciones y controles

- **test_valid**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_expiry**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_audience**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_subject**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_wrong_key**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_changed**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_future**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
