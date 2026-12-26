# Laboratorio 31. Expediente cronológico y restore

**Objetivo:** Balance de entradas y recuperación con HOLD. [Teoría](../42-proyecto.md) · [Código](../codigo/integrador.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py integrador
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "associations": 1,
  "conflict": 1,
  "duplicate": 1,
  "hypothesis": "INSUFFICIENT",
  "inputs": 9,
  "new": 5,
  "recovery": "HOLD",
  "rejected": 2,
  "restore": {
    "integrity": "ok",
    "rows": 3,
    "same": true
  },
  "tenant_a": 4,
  "triage": {
    "priority": "P2",
    "status": "REVIEW",
    "visibility": "gap"
  }
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Integrador
~~~

Resultado real: **5 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_reconciliation` | Revisar la aserción y explicar la condición observada. |
| `test_counts` | Revisar la aserción y explicar la condición observada. |
| `test_association` | Revisar la aserción y explicar la condición observada. |
| `test_restore` | Revisar la aserción y explicar la condición observada. |
| `test_tenant` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Investigar 9 líneas, verificar 5+1+1+2, argumentar incertidumbre y controles de servicio. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No prueba IR real. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
