# Laboratorio 10. Cadena de registro

**Objetivo:** Detectar alteración/truncamiento. [Lección](../13-integridad.md) · [Código](../codigo/evidencia.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py chain
~~~

Resultado observado:
~~~json
{
  "head": "82805f173118fb25100fab272f988dba128564a06a88e4d503c7a1517271b77d",
  "truncated": false,
  "valid": true
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Chain.*'
~~~
4 pruebas aprobadas; revisa entradas/aserciones:
- `test_valid` — documenta expected e interpretación.
- `test_truncate` — documenta expected e interpretación.
- `test_tamper` — documenta expected e interpretación.
- `test_duplicate` — documenta expected e interpretación.

## Paso 3
Modificar state de registro y comparar head previo. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No firma ni custodia formal. No declarar hallazgo real o certificación a partir de modelo.
