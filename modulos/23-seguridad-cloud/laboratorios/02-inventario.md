# Laboratorio 02 — inventario

[Índice](../README.md) · [Código](../codigo/inventario.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Modelo didáctico local. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

Cloud, VPS, IaaS, PaaS y SaaS: fronteras de responsabilidad. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [01](../01-modelos.md), [02](../02-planos.md), [25](../25-postura.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/inventario.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Inventario -q
~~~

Salida observada:

~~~text
{'base': [], 'sin_owner': ['metadatos'], 'sin_db': ['dependencia']}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
~~~

## Variaciones y controles

- **test_base**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_missing**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_owner**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_duplicate**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_environment**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
