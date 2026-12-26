# Laboratorio 11. Veredicto de prueba

**Objetivo:** Esperado/observado y evidencia. [Lección](../14-contrato-prueba.md) · [Código](../codigo/evaluacion.py) · [Demo](../codigo/demo.py) · [Tests](../tests/test_audit29.py).

## Preparación
Ejecuta desde raíz del módulo con biblioteca estándar Python y datos ficticios. No red, secretos ni privilegios. Describe criterio y expected antes.

## Paso 1
~~~bash
python3 -B codigo/demo.py test_verdict
~~~

Resultado observado:
~~~json
[
  "PASS",
  "FAIL",
  "UNKNOWN"
]
~~~

## Paso 2
~~~bash
python3 -B -m unittest discover -s tests -k '*TestVerdict.*'
~~~
4 pruebas aprobadas; revisa entradas/aserciones:
- `test_positive` — documenta expected e interpretación.
- `test_negative` — documenta expected e interpretación.
- `test_stale` — documenta expected e interpretación.
- `test_type` — documenta expected e interpretación.

## Paso 3
Probar DENY/OK y evidence STALE; comparar tipo. Modificar sólo fixture o copia de código de aula. Predice, ejecuta, guarda evidencia.

## Entrega
Criterio, expected, observed, ref, resultado, limitación y decisión. **Límite:** No evaluación nativa. No declarar hallazgo real o certificación a partir de modelo.
