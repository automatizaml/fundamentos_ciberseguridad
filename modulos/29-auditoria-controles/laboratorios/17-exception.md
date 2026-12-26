# Laboratorio 17. Excepción revisable

**Objetivo:** Vigencia y compensatorio. [Lección](../20-excepciones.md) · [Código](../codigo/evaluacion.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py exception
~~~

Resultado observado:
~~~json
"ACCEPTANCE_REVIEW"
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Exception.*'
~~~
3 pruebas aprobadas; revisa entradas/aserciones:
- `test_expired` — documenta expected e interpretación.
- `test_review` — documenta expected e interpretación.
- `test_no_control` — documenta expected e interpretación.

## Paso 3
Probar expiración exacta, sin control ni owner. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No acepta riesgo real. No declarar hallazgo real o certificación a partir de modelo.
