# Laboratorio 06 — redaccion

[Índice](../README.md) · [Código](../codigo/redaccion.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Mecanismo local y perfil de aula. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [07](../07-privacidad.md), [29](../29-loki.md), [43](../43-firmatraza.md).

## Comprender el programa

validate restringe campos; allowlist elimina actor/tenant crudos y HMAC separa contexto de tenant.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/redaccion.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Redaccion -q
~~~

Salida observada:

~~~text
{'campos': ['action', 'actor_ref', 'event_id', 'event_time', 'ingest_time', 'outcome', 'source', 'tenant_ref', 'trace_id'], 'misma_referencia': True, 'cruce_distinto': True}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Cambiar tenant cambia actor_ref para idéntico actor; misma entrada con otra clave no correlaciona. No imprimir clave.

Métodos ejecutados: test_allowlist, test_hidden, test_stability, test_tenant, test_key, test_delimiter. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
