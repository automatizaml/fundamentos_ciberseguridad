# Laboratorio 22 — postura

[Índice](../README.md) · [Código](../codigo/postura.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Modelo didáctico local. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

CSPM, CNAPP, inventario, exposición y verificación continua. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [25](../25-postura.md), [46](../46-integrador.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/postura.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Postura -q
~~~

Salida observada:

~~~text
{'mfa': 'COINCIDE', 'db_publica': 'REVISAR', 'storage_publico': 'COINCIDE', 'audit': 'COINCIDE', 'backup_restore': 'NO_OBSERVADO', 'metadata_restringida': 'NO_OBSERVADO'}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
~~~

## Variaciones y controles

- **test_known**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_wrong**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_absent**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_type**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
