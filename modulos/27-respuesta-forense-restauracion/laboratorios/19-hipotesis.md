# Laboratorio 19. Contraste de evidencia

**Objetivo:** Distinguir desconocido de contradictorio. [Teoría](../24-hipotesis.md) · [Código](../codigo/hipotesis.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py hipotesis
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "states": {
    "deny": "SUPPORT",
    "impact": "UNKNOWN"
  },
  "status": "INSUFFICIENT"
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Hipotesis
~~~

Resultado real: **4 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_supported` | Revisar la aserción y explicar la condición observada. |
| `test_unknown` | Revisar la aserción y explicar la condición observada. |
| `test_conflict` | Revisar la aserción y explicar la condición observada. |
| `test_empty` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Agregar evidencia contradictoria a impacto y comparar resultado. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No atribución. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
