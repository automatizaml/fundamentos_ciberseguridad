# Laboratorio 13. Deduplicación y conflicto

**Objetivo:** Evento repetido versus mismo ID con cambio. [Teoría](../17-timeline.md) · [Código](../codigo/timeline.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py timeline
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "conflicts": [
    [
      [
        "a",
        "ea3ee40b16ade4962a23f0f1a02e3a06de5a7f0da1d101903f79552a29d65516"
      ],
      "d5a50de7aca6ec029d64bedd6297654c5d3e5a2cd29ebd0e02641460e31decb6"
    ]
  ],
  "duplicate": 1
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Timeline
~~~

Resultado real: **4 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_duplicate` | Revisar la aserción y explicar la condición observada. |
| `test_conflict` | Revisar la aserción y explicar la condición observada. |
| `test_tenants` | Revisar la aserción y explicar la condición observada. |
| `test_order` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Invertir orden y cambiar outcome; distinguir conflicto y duplicado. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No almacén forense productivo. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
