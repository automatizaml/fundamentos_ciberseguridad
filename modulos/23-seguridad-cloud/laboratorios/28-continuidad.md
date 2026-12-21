# Laboratorio 28 — continuidad

[Índice](../README.md) · [Código](../codigo/continuidad.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Modelo didáctico local. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Recuperación ante desastre: backup/restore, pilot light, warm standby. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [32](../32-dr.md), [43](../43-odoo.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/continuidad.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Continuidad -q
~~~

Salida observada:

~~~text
{'loss_min': 10, 'restore_min': 55, 'rpo_ok': True, 'rto_ok': True}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
~~~

## Variaciones y controles

- **test_loss**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_duration**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_rpo**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_rto**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
