# Laboratorio 19 — retencion

[Índice](../README.md) · [Código](../codigo/retencion.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Modelo didáctico local. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Versionado, Object Lock, backups inmutables y recuperación. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [22](../22-retencion.md), [34](../34-snapshots.md), [41](../41-firma.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/retencion.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Retencion -q
~~~

Salida observada:

~~~text
{'antes': False, 'despues': True, 'hold': False, 'app': False}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
~~~

## Variaciones y controles

- **test_before**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_after**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_hold**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_role**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
