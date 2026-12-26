# Laboratorio 25. Gate de críticos

**Objetivo:** HOLD hasta evidencia y owner. [Lección](../34-gate.md) · [Código](../codigo/controles.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py audit_gate
~~~

Resultado observado:
~~~json
{
  "critical_not_pass": [
    "C2"
  ],
  "state": "HOLD"
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Gate.*'
~~~
4 pruebas aprobadas; revisa entradas/aserciones:
- `test_hold` — documenta expected e interpretación.
- `test_owner` — documenta expected e interpretación.
- `test_candidate` — documenta expected e interpretación.
- `test_no_critical` — documenta expected e interpretación.

## Paso 3
Cambiar crítico a PASS sin owner, verificar HOLD. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No certificación. No declarar hallazgo real o certificación a partir de modelo.
