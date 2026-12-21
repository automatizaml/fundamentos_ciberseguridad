# Laboratorio 17 — llaves

[Índice](../README.md) · [Código](../codigo/llaves.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Modelo didáctico local. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

KMS, HSM, jerarquía de claves, permisos y rotación. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [20](../20-kms.md), [41](../41-firma.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/llaves.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Llaves -q
~~~

Salida observada:

~~~text
{'app': True, 'admin_decrypt': False, 'disabled': False, 'destroy_sin_restore': False}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variaciones y controles

- **test_app**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_admin**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_disabled**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_no_restore**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_destroy**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
