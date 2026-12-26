# Laboratorio 26. Informe integral

**Objetivo:** Seis criterios, dashboard, gate. [Lección](../35-proyecto.md) · [Código](../codigo/integrador.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py integrador
~~~

Resultado observado:
~~~json
{
  "backup_lab": {
    "actual": 2,
    "exact": true,
    "expected": 2,
    "integrity": "ok",
    "origin_later": 3
  },
  "controls": {
    "A29-01": "PASS",
    "A29-02": "FAIL",
    "A29-03": "PASS",
    "A29-04": "PARTIAL",
    "A29-05": "UNKNOWN",
    "A29-06": "FAIL"
  },
  "gate": {
    "critical_not_pass": [
      "A29-02",
      "A29-04",
      "A29-06"
    ],
    "state": "HOLD"
  },
  "metrics": {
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
  },
  "pairs": 6,
  "tenant_lab": {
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
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Integrator.*'
~~~
4 pruebas aprobadas; revisa entradas/aserciones:
- `test_six` — documenta expected e interpretación.
- `test_states` — documenta expected e interpretación.
- `test_coverage` — documenta expected e interpretación.
- `test_hold` — documenta expected e interpretación.

## Paso 3
Calcular 4/6, 2/6, 2/4, tres críticos pendientes; plantear retest. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No auditoría productiva. No declarar hallazgo real o certificación a partir de modelo.
