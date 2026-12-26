# Laboratorio 32. SQLite WAL en disco

**Objetivo:** Copia del motor a archivo, hash, snapshot aislado. [Teoría](../28-sqlite.md) · [Código](../codigo/restore_disk.py) · [Demostración](../codigo/demo.py) · [Pruebas](../tests/test_ir27.py).

## Preparación
Desde la raíz del módulo, Python 3 y biblioteca estándar, sin red, sin credenciales, sin sudo. No adaptar a fuentes de terceros. Leer el código: identificar entradas, validación, resultado y límite.

## 1. Ejecutar el ejemplo

~~~bash
python3 -B codigo/demo.py restore_disk
~~~

Salida observada (fixture de aula; hashes de archivos de motor pueden variar):

~~~json
{
  "integrity": "ok",
  "mode": "wal",
  "origin": 3,
  "restore": 2,
  "sha256": "a7393bbfcf81c37b0045eca3d1724dcaa3aea5384dae13374e0fbae5f2a9c9c5"
}
~~~

## 2. Prueba de contrato

~~~bash
python3 -B -m unittest discover -s tests -k RestoreDisk
~~~

Resultado real: **4 pruebas aprobadas**. Las pruebas aíslan un comportamiento: revisar el setup, la entrada, el resultado esperado y los negativos antes de editar.

| Caso | Objetivo de inspección |
|---|---|
| `test_wal` | Revisar la aserción y explicar la condición observada. |
| `test_restore` | Revisar la aserción y explicar la condición observada. |
| `test_no_overwrite` | Revisar la aserción y explicar la condición observada. |
| `test_hash` | Revisar la aserción y explicar la condición observada. |

## 3. Práctica independiente
Comprobar 3 filas origen vs 2 restore, comparar digest y negativa de overwrite. Trabaja en una copia de los ejemplos de aula; antes de ejecutar, predice el resultado, conserva comando, salida reducida y comparación con la predicción. Si una condición no se cumple, explica por qué el resultado debe ser REVISAR/HOLD, no una excepción ignorada. 

## 4. Entrega
Una evidencia positiva, una negativa, una explicación de la propiedad que se comprueba y el límite. **Límite:** Sólo temporal propio; no copia WAL viva. El éxito local no acredita un control de producción. El alumno no cambia sistemas reales.
