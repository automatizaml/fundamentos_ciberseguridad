# Laboratorio 06. Plazos internos y backlog

**Objetivo:** Diferenciar vencimiento y cierre. [Lección](../19-plan-accion.md) · [Código](../codigo/plan.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py deadline
~~~

Resultado observado:
~~~json
"OVERDUE"
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*Deadline.*'
~~~
3 pruebas aprobadas; revisa entradas/aserciones:
- `test_due` — documenta expected e interpretación.
- `test_overdue` — documenta expected e interpretación.
- `test_closed` — documenta expected e interpretación.

## Paso 3
Cambiar instante exacto y posterior, comparar cerrado. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No plazo legal. No declarar hallazgo real o certificación a partir de modelo.
