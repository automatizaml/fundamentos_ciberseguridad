# Laboratorio 09 — rutas

[Índice](../README.md) · [Código](../codigo/rutas.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Mecanismo nativo local más modelo. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Tablas de rutas, gateway, NAT, private subnets e IPv6. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [11](../11-routing.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/rutas.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Rutas -q
~~~

Salida observada:

~~~text
{'db': 'private', 'publico': 'nat', 'v6': 'local-v6', 'v6_otro': 'deny'}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK
~~~

## Variaciones y controles

- **test_specific**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_default**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_ipv6**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_no_route**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_ambiguous**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
