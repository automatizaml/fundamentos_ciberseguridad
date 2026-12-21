# Laboratorio 29 — restore

[Índice](../README.md) · [Código](../codigo/restore.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Mecanismo nativo local más modelo. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Ejercicio de backup y restore coherente de base y documentos. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [33](../33-restore-db.md), [43](../43-odoo.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/restore.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Restore -q
~~~

Salida observada:

~~~text
{'integridad': True, 'coherente': True, 'distinto_origen': True, 'documento_alterado': False}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.004s

OK
~~~

## Variaciones y controles

- **test_integrity**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_consistent**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_point**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_bad_doc**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
