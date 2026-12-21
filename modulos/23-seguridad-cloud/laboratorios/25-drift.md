# Laboratorio 25 — drift

[Índice](../README.md) · [Código](../codigo/drift.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Modelo didáctico local. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Deriva de infraestructura, idempotencia, cambios y aprobación. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [28](../28-drift.md), [44](../44-migracion.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/drift.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Drift -q
~~~

Salida observada:

~~~text
{'missing': ['region'], 'extra': ['extra'], 'changed': ['db.public']}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
~~~

## Variaciones y controles

- **test_changed**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_missing**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_extra**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_equal**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
