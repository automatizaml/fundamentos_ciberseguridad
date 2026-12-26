# Laboratorio 03. Muestra reproducible

**Objetivo:** Selección sin reemplazo con semilla. [Lección](../09-muestra.md) · [Código](../codigo/plan.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py sample
~~~

Resultado observado:
~~~json
[
  "a1",
  "a2"
]
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Sample.*'
~~~
4 pruebas aprobadas; revisa entradas/aserciones:
- `test_count` — documenta expected e interpretación.
- `test_repeat` — documenta expected e interpretación.
- `test_oversize` — documenta expected e interpretación.
- `test_duplicate` — documenta expected e interpretación.

## Paso 3
Invertir población, cambiar tamaño y duplicar ID; comparar. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No garantiza representatividad. No declarar hallazgo real o certificación a partir de modelo.
