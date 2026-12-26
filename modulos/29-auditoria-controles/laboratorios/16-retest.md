# Laboratorio 16. Retest y candidato de cierre

**Objetivo:** Nueva evidencia, scope y negativos. [Lección](../21-retest.md) · [Código](../codigo/evaluacion.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py retest
~~~

Resultado observado:
~~~json
"CLOSED_CANDIDATE"
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Retest.*'
~~~
6 pruebas aprobadas; revisa entradas/aserciones:
- `test_candidate` — documenta expected e interpretación.
- `test_cross` — documenta expected e interpretación.
- `test_stale` — documenta expected e interpretación.
- `test_missing` — documenta expected e interpretación.
- `test_owner` — documenta expected e interpretación.
- `test_missing_version` — documenta expected e interpretación.

## Paso 3
Quitar negativo, mudar tenant o conservar versión. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No aprobación formal. No declarar hallazgo real o certificación a partir de modelo.
