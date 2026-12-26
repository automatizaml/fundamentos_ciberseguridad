# Laboratorio 15. Hallazgo válido como estructura

**Objetivo:** Criterio, condición, evidencia e impacto. [Lección](../17-hallazgos.md) · [Código](../codigo/evaluacion.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py finding
~~~

Resultado observado:
~~~json
{
  "criterion": "C1",
  "evidence": "e1",
  "expected": "DENY",
  "impact": "tenant exposure hypothetical",
  "observed": "negative returned OK",
  "owner": "owner",
  "state": "OPEN_REVIEW"
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Finding.*'
~~~
3 pruebas aprobadas; revisa entradas/aserciones:
- `test_state` — documenta expected e interpretación.
- `test_missing` — documenta expected e interpretación.
- `test_owner` — documenta expected e interpretación.

## Paso 3
Omitir referencia/owner; justificar rechazo. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No comprueba veracidad de texto. No declarar hallazgo real o certificación a partir de modelo.
