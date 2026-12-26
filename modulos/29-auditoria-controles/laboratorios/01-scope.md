# Laboratorio 01. Alcance de evaluación

**Objetivo:** Contrato de ámbito y expiración. [Lección](../05-independencia.md) · [Código](../codigo/plan.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py scope
~~~

Resultado observado:
~~~json
"PLAN_ONLY"
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Scope.*'
~~~
5 pruebas aprobadas; revisa entradas/aserciones:
- `test_allow` — documenta expected e interpretación.
- `test_cross` — documenta expected e interpretación.
- `test_expired` — documenta expected e interpretación.
- `test_self` — documenta expected e interpretación.
- `test_owner_required` — documenta expected e interpretación.

## Paso 3
Cambiar tenant, owner y fecha; justificar OUT_OF_SCOPE y EXPIRED. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No autenticación de aprobador real. No declarar hallazgo real o certificación a partir de modelo.
