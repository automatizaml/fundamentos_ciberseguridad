# Laboratorio 05. Límite superior binomial

**Objetivo:** Derivar incertidumbre de cero fallas. [Lección](../11-incertidumbre.md) · [Código](../codigo/plan.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py zero_upper
~~~

Resultado observado:
~~~json
{
  "n100": 0.029513049607039932,
  "n30": 0.09503385285530408
}
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*ZeroUpper.*'
~~~
4 pruebas aprobadas; revisa entradas/aserciones:
- `test_n30` — documenta expected e interpretación.
- `test_decrease` — documenta expected e interpretación.
- `test_empty` — documenta expected e interpretación.
- `test_invalid` — documenta expected e interpretación.

## Paso 3
Calcular n=50 y n=100; explicar supuestos. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No aplicar a selección dirigida. No declarar hallazgo real o certificación a partir de modelo.
