# Laboratorio 15 — enlace

[Índice](../README.md) · [Código](../codigo/enlace.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Mecanismo nativo local más modelo. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Object storage, buckets, ACL, políticas, prefijos y tenants. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [17](../17-objetos.md), [18](../18-enlaces.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/enlace.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Enlace -q
~~~

Salida observada:

~~~text
{'valid': True, 'expired': False, 'otro': False, 'bytes': 32}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variaciones y controles

- **test_valid**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_expiry**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_tenant**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_operation**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_key**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_tamper**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
