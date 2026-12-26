# Laboratorio 02. Matriz criterios-activos

**Objetivo:** Pares aplicables sin duplicados. [Lección](../06-alcance.md) · [Código](../codigo/plan.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py matrix
~~~

Resultado observado:
~~~json
[
  [
    "C1",
    "app"
  ]
]
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Matrix.*'
~~~
3 pruebas aprobadas; revisa entradas/aserciones:
- `test_app` — documenta expected e interpretación.
- `test_db` — documenta expected e interpretación.
- `test_duplicate` — documenta expected e interpretación.

## Paso 3
Añadir activo DB, luego duplicar ID de criterio; revisar población. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No determina aplicabilidad normativa. No declarar hallazgo real o certificación a partir de modelo.
