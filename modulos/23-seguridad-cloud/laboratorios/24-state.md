# Laboratorio 24 — state

[Índice](../README.md) · [Código](../codigo/state.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Mecanismo nativo local más modelo. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Terraform/OpenTofu state, locking, versiones y secretos. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [27](../27-state.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/state.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k State -q
~~~

Salida observada:

~~~text
{'sin_aprobacion': True, 'ok': True, 'stale': True, 'serial': 1}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.001s

OK
~~~

## Variaciones y controles

- **test_initial**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_no_approval**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_update**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_stale**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
