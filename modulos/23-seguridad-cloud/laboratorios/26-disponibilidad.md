# Laboratorio 26 — disponibilidad

[Índice](../README.md) · [Código](../codigo/disponibilidad.py) · [Pruebas](../tests/test_cloud23.py)

**Modalidad:** Modelo didáctico local. Sin credenciales, acceso a proveedor, red externa ni cambios al host.

## Objetivo

SLA, SLO, SLI, presupuestos de error y dependencias. Lee la función demo y las aserciones; identifica qué entrada representa identidad, alcance, estado o tiempo. Predice la salida completa antes de ejecutar.

Lecciones: [29](../29-disponibilidad.md), [30](../30-zonas.md).

## Ejecución desde el directorio del módulo

~~~bash
python3 -B codigo/disponibilidad.py
python3 -B -m unittest discover -s tests -p test_cloud23.py -k Disponibilidad -q
~~~

Salida observada:

~~~text
{'minutos_30d_999': 43.2, 'serie': 0.998001, 'paralelo_independiente': 0.9999}
~~~

Regresión del laboratorio:

~~~text
----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
~~~

## Variaciones y controles

- **test_error_budget**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_series**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_parallel**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.
- **test_range**: lee la aserción y predice la decisión; ejecuta de forma individual con el comando del anexo B.

En una copia desechable, deriva un caso de frontera adicional cambiando sólo un atributo; fija el resultado esperado antes de ejecutar. Registra la comparación con el modelo inicial. No cambies el código original para que la prueba pase artificialmente.

## Criterio de aceptación

Salida explicada, todas las aserciones exitosas, variación documentada con causa y evidencia, y al menos una limitación al pasar a un servicio real. El paso local no autoriza producción. Para evidencia real usa el [protocolo de staging](../anexos/E-staging.md).
