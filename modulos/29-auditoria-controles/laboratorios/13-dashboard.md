# Laboratorio 13. Indicadores con denominador

**Objetivo:** Cobertura y aprobación aplicable/concluyente. [Lección](../16-metricas.md) · [Código](../codigo/evaluacion.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py dashboard
~~~

Resultado observado:
~~~json
{
  "applicable": 6,
  "conclusive_coverage": 0.6666666666666666,
  "counts": {
    "FAIL": 2,
    "NA": 0,
    "PARTIAL": 1,
    "PASS": 2,
    "UNKNOWN": 1
  },
  "pass_of_applicable": 0.3333333333333333,
  "pass_of_conclusive": 0.5
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Dashboard.*'
~~~
4 pruebas aprobadas; revisa entradas/aserciones:
- `test_coverage` — documenta expected e interpretación.
- `test_pass_all` — documenta expected e interpretación.
- `test_pass_concl` — documenta expected e interpretación.
- `test_empty` — documenta expected e interpretación.

## Paso 3
Añadir NA y unknown; explicar porcentajes. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No score de seguridad. No declarar hallazgo real o certificación a partir de modelo.
