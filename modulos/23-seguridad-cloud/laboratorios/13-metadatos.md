# Laboratorio 13 — metadatos

[Índice](../README.md) · [Código](../codigo/metadatos.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Modelo didáctico local. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Identidades de instancia, metadata y protección de workloads. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [15](../15-metadata.md), [42](../42-deepquery.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/metadatos.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Metadatos -q
~~~

Salida observada:

~~~text
{'agent': True, 'app': False, 'sin_sesion': False}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
~~~

## Variaciones y controles

- **test_agent**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_app**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_session**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_operation**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
