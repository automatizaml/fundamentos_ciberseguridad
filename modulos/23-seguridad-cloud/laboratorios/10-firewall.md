# Laboratorio 10 — firewall

[Índice](../README.md) · [Código](../codigo/firewall.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Modelo didáctico local. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Security groups, NACL, NSG, seguridad de proveedor y host. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [12](../12-firewall.md), [13](../13-segmentacion.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/firewall.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Firewall -q
~~~

Salida observada:

~~~text
{'acl_allow': True, 'acl_deny': False, 'db': False, 'return': True, 'new_reverse': False}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variaciones y controles

- **test_acl_allow**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_acl_order**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_acl_port**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_sg_db**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_return**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_new**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
