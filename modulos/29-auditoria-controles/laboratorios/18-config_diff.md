# Laboratorio 18. Deriva de configuración

**Objetivo:** Comparación estricta con baseline. [Lección](../22-config.md) · [Código](../codigo/controles.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py config_diff
~~~

Resultado observado:
~~~json
{
  "logging": {
    "expected": true,
    "observed": null,
    "state": "UNKNOWN"
  },
  "mfa": {
    "expected": true,
    "observed": false,
    "state": "FAIL"
  },
  "scope": {
    "expected": "sandbox",
    "observed": "sandbox",
    "state": "PASS"
  }
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*ConfigDiff.*'
~~~
4 pruebas aprobadas; revisa entradas/aserciones:
- `test_exact` — documenta expected e interpretación.
- `test_type` — documenta expected e interpretación.
- `test_missing` — documenta expected e interpretación.
- `test_drift` — documenta expected e interpretación.

## Paso 3
Cambiar bool a 1, omitir key, distinguir UNKNOWN. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No estado runtime real. No declarar hallazgo real o certificación a partir de modelo.
