# Laboratorio 23. Restore SQLite real

**Objetivo:** Snapshot de dos filas y origen3. [Lección](../26-backup.md) · [Código](../codigo/controles.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py backup_contract
~~~

Resultado observado:
~~~json
{
  "actual": 2,
  "exact": true,
  "expected": 2,
  "integrity": "ok",
  "origin_later": 3
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Backup.*'
~~~
3 pruebas aprobadas; revisa entradas/aserciones:
- `test_exact` — documenta expected e interpretación.
- `test_integrity` — documenta expected e interpretación.
- `test_snapshot` — documenta expected e interpretación.

## Paso 3
Comparar punto de recuperación; justificar límites. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No PG/SQLServer ni storage. No declarar hallazgo real o certificación a partir de modelo.
