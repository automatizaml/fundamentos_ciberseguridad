# Laboratorio 16 — envelope

[Índice](../README.md) · [Código](../codigo/envelope.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Mecanismo nativo local más modelo. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Cifrado en tránsito y reposo, DEK/KEK y envelope encryption. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [19](../19-cifrado.md), [41](../41-firma.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/envelope.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Envelope -q
~~~

Salida observada:

~~~text
{'roundtrip': True, 'tenant_rechazado': True, 'rewrap': True, 'cipher_igual': True, 'old_rechazado': True}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 7 tests in 0.002s

OK
~~~

## Variaciones y controles

- **test_roundtrip**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_tenant**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_key**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_cipher**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_rewrap**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_old**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_limit**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
