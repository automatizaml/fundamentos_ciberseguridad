# Laboratorio 04. Muestreo estratificado

**Objetivo:** Cuotas por grupo. [Lección](../10-estratos.md) · [Código](../codigo/plan.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py stratified
~~~

Resultado observado:
~~~json
{
  "a": [
    "a1"
  ],
  "b": [
    "b2"
  ]
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Stratified.*'
~~~
3 pruebas aprobadas; revisa entradas/aserciones:
- `test_quota` — documenta expected e interpretación.
- `test_repeat` — documenta expected e interpretación.
- `test_missing` — documenta expected e interpretación.

## Paso 3
Cambiar cuotas y omitir estrato; explicar sesgo. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No inferencia automática. No declarar hallazgo real o certificación a partir de modelo.
