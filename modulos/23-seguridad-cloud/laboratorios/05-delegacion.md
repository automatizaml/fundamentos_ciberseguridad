# Laboratorio 05 — delegacion

[Índice](../README.md) · [Código](../codigo/delegacion.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Modelo didáctico local. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Roles, STS, credenciales temporales y delegación de autoridad. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [07](../07-sesiones.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/delegacion.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Delegacion -q
~~~

Salida observada:

~~~text
{'vigente': True, 'vencida': False, 'otra': False, 'sin_mfa': True}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variaciones y controles

- **test_live**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_expiry**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_scope**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_mfa**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_ttl**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_future**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
