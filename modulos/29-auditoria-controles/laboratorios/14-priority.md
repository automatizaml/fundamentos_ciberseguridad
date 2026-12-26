# Laboratorio 14. Prioridad cualitativa

**Objetivo:** Impacto/exposición/confianza. [Lección](../18-prioridad.md) · [Código](../codigo/evaluacion.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py priority
~~~

Resultado observado:
~~~json
"P1"
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Priority.*'
~~~
3 pruebas aprobadas; revisa entradas/aserciones:
- `test_p1` — documenta expected e interpretación.
- `test_uncertain` — documenta expected e interpretación.
- `test_low` — documenta expected e interpretación.

## Paso 3
Comparar high conocido confirmado y unknown. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No CVSS ni cálculo de exposición. No declarar hallazgo real o certificación a partir de modelo.
