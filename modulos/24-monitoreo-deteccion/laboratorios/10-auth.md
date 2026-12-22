# Laboratorio 10 — auth

[Índice](../README.md) · [Código](../codigo/auth.py) · [Pruebas](../tests/test_monitor24.py)

**Modalidad:** Modelo didáctico local. Usuario sin privilegios, datos sintéticos; sin daemon ni red externa.

Lecciones: [12](../12-linux-audit.md), [37](../37-deteccion-auth.md), [43](../43-firmatraza.md).

## Comprender el programa

Estado por tenant+actor, ventana inclusiva y limpia al éxito; evidencia sintética previa dedup.

Antes de ejecutar, predice salida y caso negativo.

## Ejecutar desde el directorio del módulo

~~~bash
python3 -B codigo/auth.py
python3 -B -m unittest discover -s tests -p test_monitor24.py -k Auth -q
~~~

Salida observada:

~~~text
{'alerts': [{'tenant': 'tenant-a', 'actor': 'actor-a', 'failures': 3, 't': 200}], 'few': [], 'expired': []}
~~~

Regresión local:

~~~text
----------------------------------------------------------------------
Ran 6 tests in 0.000s

OK
~~~

## Variación propia

Mueve éxito fuera ventana o a tenant-b; no alerta. Diseña benigno que matchee y proceso triage.

Métodos ejecutados: test_alert, test_min, test_expired, test_tenant, test_actor, test_order. Comandos individuales en anexo B.

## Aceptación

Predicción contrastada, variación en copia desechable, casos positivos y negativos, evidencia y límite de aplicación. Para servicios reales consulta [staging](../anexos/E-staging.md). No modificar un servidor.
