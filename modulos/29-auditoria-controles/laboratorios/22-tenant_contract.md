# Laboratorio 22. SQLite capa app multitenant

**Objetivo:** Positivos a/b y negativos. [Lección](../25-saas.md) · [Código](../codigo/controles.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py tenant_contract
~~~

Resultado observado:
~~~json
{
  "a": [
    "OK",
    "signed"
  ],
  "b": [
    "OK",
    "pending"
  ],
  "cross": [
    "DENY",
    null
  ],
  "missing": [
    "NOT_FOUND",
    null
  ],
  "role": [
    "DENY",
    null
  ]
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Tenant.*'
~~~
5 pruebas aprobadas; revisa entradas/aserciones:
- `test_positive_a` — documenta expected e interpretación.
- `test_positive_b` — documenta expected e interpretación.
- `test_cross` — documenta expected e interpretación.
- `test_role` — documenta expected e interpretación.
- `test_not_found` — documenta expected e interpretación.

## Paso 3
Explicar d1 compartido por tenants, invitado e inexistente. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No RLS PostgreSQL. No declarar hallazgo real o certificación a partir de modelo.
