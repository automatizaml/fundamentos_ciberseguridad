# Laboratorio 09. Evidencia divulgable limitada

**Objetivo:** Allowlist y longitud. [Lección](../13-integridad.md) · [Código](../codigo/evidencia.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py minimize
~~~

Resultado observado:
~~~json
{
  "id": "f1",
  "status": "FAIL",
  "tenant": "a"
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Minimize.*'
~~~
3 pruebas aprobadas; revisa entradas/aserciones:
- `test_secret` — documenta expected e interpretación.
- `test_length` — documenta expected e interpretación.
- `test_type` — documenta expected e interpretación.

## Paso 3
Añadir secreto ficticio, dato tipo lista y texto largo. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No anonimización. No declarar hallazgo real o certificación a partir de modelo.
