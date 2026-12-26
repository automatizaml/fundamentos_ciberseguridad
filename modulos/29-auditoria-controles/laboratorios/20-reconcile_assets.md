# Laboratorio 20. Reconciliar activos

**Objetivo:** Inventario faltante e inesperado. [Lección](../24-inventario.md) · [Código](../codigo/controles.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py reconcile_assets
~~~

Resultado observado:
~~~json
{
  "matched": [
    "api"
  ],
  "missing": [
    "db"
  ],
  "unmanaged": [
    "extra"
  ]
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Assets.*'
~~~
3 pruebas aprobadas; revisa entradas/aserciones:
- `test_missing` — documenta expected e interpretación.
- `test_extra` — documenta expected e interpretación.
- `test_duplicate` — documenta expected e interpretación.

## Paso 3
Duplicar entrada y añadir otro activo. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No escaneo. No declarar hallazgo real o certificación a partir de modelo.
