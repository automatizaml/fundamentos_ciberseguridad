# Laboratorio 04 — iam

[Índice](../README.md) · [Código](../codigo/iam.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Modelo didáctico local. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

IAM: principal, recurso, acción, contexto y decisión efectiva. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [05](../05-iam.md), [06](../06-rbac-abac.md), [37](../37-aws.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/iam.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k IAM -q
~~~

Salida observada:

~~~text
{'allow': 'ALLOW', 'boundary': 'LIMIT_DENY', 'deny': 'EXPLICIT_DENY', 'other': 'IMPLICIT_DENY'}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 7 tests in 0.001s

OK
~~~

## Variaciones y controles

- **test_allow**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_explicit**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_implicit**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_boundary**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_org**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_shape**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_matrix**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
