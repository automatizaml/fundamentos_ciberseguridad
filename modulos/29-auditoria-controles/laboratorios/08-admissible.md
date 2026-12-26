# Laboratorio 08. Admisibilidad contextual

**Objetivo:** Scope, versión, vigencia. [Lección](../12-evidencia.md) · [Código](../codigo/evidencia.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py admissible
~~~

Resultado observado:
~~~json
"ADMISSIBLE"
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Admissible.*'
~~~
5 pruebas aprobadas; revisa entradas/aserciones:
- `test_ok` — documenta expected e interpretación.
- `test_wrong_scope` — documenta expected e interpretación.
- `test_old` — documenta expected e interpretación.
- `test_version` — documenta expected e interpretación.
- `test_future` — documenta expected e interpretación.

## Paso 3
Cambiar versión, tenant, tiempo a futuro y antigüedad. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** Modelo, no evidencia real. No declarar hallazgo real o certificación a partir de modelo.
