# Laboratorio 07. Manifiesto y evidencia criptográfica

**Objetivo:** SHA-256 y diferencias de inventario. [Teoría](../10-hashes.md) · [Código](../codigo/huella.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py huella
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "changed": [
    "a"
  ],
  "extra": [
    "c"
  ],
  "missing": [
    "b"
  ]
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Huella
~~~

Resultado real: **5 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_sha` | Revisar la aserción y explicar la condición observada. |
| `test_manifest` | Revisar la aserción y explicar la condición observada. |
| `test_changed` | Revisar la aserción y explicar la condición observada. |
| `test_hmac` | Revisar la aserción y explicar la condición observada. |
| `test_hmac_change` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Modificar, quitar y agregar artefacto; comparar verificación HMAC ante cambio. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No asegura origen ni custodia legal por sí solo. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
