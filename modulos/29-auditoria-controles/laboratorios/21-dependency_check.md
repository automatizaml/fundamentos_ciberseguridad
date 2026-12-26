# Laboratorio 21. Deriva de release

**Objetivo:** Versiones faltantes/distintas. [Lección](../24-inventario.md) · [Código](../codigo/controles.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py dependency_check
~~~

Resultado observado:
~~~json
{
  "drift": [
    "app"
  ],
  "missing": [
    "db"
  ],
  "unexpected": [
    "other"
  ]
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Dependency.*'
~~~
3 pruebas aprobadas; revisa entradas/aserciones:
- `test_drift` — documenta expected e interpretación.
- `test_missing` — documenta expected e interpretación.
- `test_unexpected` — documenta expected e interpretación.

## Paso 3
Cambiar v1 a v2 en modelo; no inferir CVE. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No SBOM nativo. No declarar hallazgo real o certificación a partir de modelo.
