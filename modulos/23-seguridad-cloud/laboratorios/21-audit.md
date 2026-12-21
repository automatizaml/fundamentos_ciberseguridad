# Laboratorio 21 — audit

[Índice](../README.md) · [Código](../codigo/audit.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Mecanismo nativo local más modelo. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Audit logs cloud, CloudTrail, Activity Log y Cloud Audit Logs. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [24](../24-auditoria.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/audit.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Audit -q
~~~

Salida observada:

~~~text
{'ok': True, 'alterado': False, 'truncado': False, 'reordenado': False}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.001s

OK
~~~

## Variaciones y controles

- **test_ok**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_tamper**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_truncate**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_reorder**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_rebuilt**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
