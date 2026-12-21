# Laboratorio 27 — failover

[Índice](../README.md) · [Código](../codigo/failover.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Modelo didáctico local. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Replicación síncrona/asíncrona, quorum, lag y fencing. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [31](../31-replicacion.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/failover.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Failover -q
~~~

Salida observada:

~~~text
{'replica': 'r2', 'rpo_10': None, 'sin_fence': None}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
~~~

## Variaciones y controles

- **test_choose**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_rpo**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_fence**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_verified**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
