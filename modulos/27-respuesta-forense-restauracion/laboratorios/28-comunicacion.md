# Laboratorio 28. Separar hechos e hipótesis

**Objetivo:** Borrador con evidencia referenciada. [Teoría](../36-comunicacion.md) · [Código](../codigo/comunicacion.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py comunicacion
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "actions_proposed": [],
  "case": "c",
  "facts": [
    {
      "evidence": "e1",
      "text": "denied"
    }
  ],
  "hypotheses": [
    "possible"
  ],
  "status": "DRAFT_REVIEW",
  "unknowns": [
    "impact"
  ]
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Comunicacion
~~~

Resultado real: **3 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_draft` | Revisar la aserción y explicar la condición observada. |
| `test_evidence` | Revisar la aserción y explicar la condición observada. |
| `test_separation` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Quitar ref y validar rechazo; incorporar unknown sin presentarlo como hecho. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No envío ni asesoría legal. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
