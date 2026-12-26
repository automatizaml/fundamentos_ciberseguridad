# Laboratorio 12. Estados de control

**Objetivo:** Requeridos y NA aprobado. [Lección](../15-veredictos.md) · [Código](../codigo/evaluacion.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py control_verdict
~~~

Resultado observado:
~~~json
[
  "PARTIAL",
  "FAIL"
]
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*ControlVerdict.*'
~~~
5 pruebas aprobadas; revisa entradas/aserciones:
- `test_pass` — documenta expected e interpretación.
- `test_partial` — documenta expected e interpretación.
- `test_fail` — documenta expected e interpretación.
- `test_na` — documenta expected e interpretación.
- `test_na_unknown` — documenta expected e interpretación.

## Paso 3
Quitar test negativo y luego FAIL; probar NA sin aprobación. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** Taxonomía de aula. No declarar hallazgo real o certificación a partir de modelo.
