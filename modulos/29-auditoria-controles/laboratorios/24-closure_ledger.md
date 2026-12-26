# Laboratorio 24. CAS y rollback

**Objetivo:** Actualizar expediente sin duplicar. [Lección](../27-ledger.md) · [Código](../codigo/controles.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py closure_ledger
~~~

Resultado observado:
~~~json
{
  "cross": 0,
  "stale": 0,
  "state": [
    "RETESTED",
    1
  ],
  "updated": 1
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Ledger.*'
~~~
4 pruebas aprobadas; revisa entradas/aserciones:
- `test_update` — documenta expected e interpretación.
- `test_stale` — documenta expected e interpretación.
- `test_cross` — documenta expected e interpretación.
- `test_rollback` — documenta expected e interpretación.

## Paso 3
Explicar rowcount repetido y tenant incorrecto, rollback. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No cierre real. No declarar hallazgo real o certificación a partir de modelo.
