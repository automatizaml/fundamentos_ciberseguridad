# Laboratorio 12. Procedencia y normalización

**Objetivo:** Binding de sensor y scope. [Teoría](../16-normalizacion.md) · [Código](../codigo/eventos.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py eventos
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "asset": "firma-a",
  "hash": "457b2797c920597b9e62b3beab937bc19b21ad88f762a2bec6684a1d2792ccc5",
  "key": "ea3ee40b16ade4962a23f0f1a02e3a06de5a7f0da1d101903f79552a29d65516",
  "kind": "access",
  "outcome": "denied",
  "received": "2026-12-26T12:01:00+00:00",
  "request_id": "rq",
  "sensor": "s",
  "source": "app",
  "t": "2026-12-26T12:00:00+00:00",
  "tenant": "a"
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k Eventos
~~~

Resultado real: **5 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_norm` | Revisar la aserción y explicar la condición observada. |
| `test_scope` | Revisar la aserción y explicar la condición observada. |
| `test_source` | Revisar la aserción y explicar la condición observada. |
| `test_conflict` | Revisar la aserción y explicar la condición observada. |
| `test_privacy` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Enviar campo tenant que contradice binding y un secreto ficticio; confirmar rechazo/minimización. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** No API real. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
