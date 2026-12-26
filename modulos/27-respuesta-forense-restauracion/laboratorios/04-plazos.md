# Laboratorio 04. Objetivos internos de respuesta

**Objetivo:** Calcular vencimiento y distinguir pendiente. [Teoría](../02-preparacion.md) · [Código](../codigo/plazos.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py plazos
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "ack": {
    "due": "2026-12-26T12:01:00+00:00",
    "state": "DUE_REVIEW"
  },
  "review": {
    "due": "2026-12-26T12:15:00+00:00",
    "state": "PENDING"
  }
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Plazos
~~~

Resultado real: **4 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_due` | Revisar la aserción y explicar la condición observada. |
| `test_pending` | Revisar la aserción y explicar la condición observada. |
| `test_reversed` | Revisar la aserción y explicar la condición observada. |
| `test_negative` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Cambiar objetivos de 1 y 15 minutos, simular instante exacto de vencimiento; no usar timezone ingenua. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No calcula plazo normativo. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
