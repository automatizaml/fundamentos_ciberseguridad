# Laboratorio 07. Integridad de evidencia

**Objetivo:** SHA y comparación de mapas. [Lección](../13-integridad.md) · [Código](../codigo/evidencia.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py manifest
~~~

Resultado observado:
~~~json
{
  "changed": [
    "a"
  ],
  "extra": [
    "c"
  ],
  "missing": [
    "b"
  ]
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Manifest.*'
~~~
4 pruebas aprobadas; revisa entradas/aserciones:
- `test_sha` — documenta expected e interpretación.
- `test_same` — documenta expected e interpretación.
- `test_change` — documenta expected e interpretación.
- `test_limit` — documenta expected e interpretación.

## Paso 3
Modificar, quitar, agregar bytes ficticios. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** Hash no prueba origen. No declarar hallazgo real o certificación a partir de modelo.
