# Laboratorio 03 — SQLite, dedup y consultas parametrizadas

[Índice](../README.md) · [Teoría](../07-deduplicacion.md) · [Código](../codigo/almacen.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar sqlite, dedup y consultas parametrizadas con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

init crea PK multitenant y tabla de conflictos; insert compara hash dentro de transacción local; query usa bind parameters.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py almacen
python3 -B -m unittest discover -s tests -p test_siem26.py -k Almacen -v
~~~

Salida observada (JSON reindentado):

~~~json
{
  "a": 1,
  "b": 0,
  "states": [
    "INSERTED",
    "DUPLICATE",
    "CONFLICT"
  ]
}
~~~

La clase Almacen prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Repite id y cambia outcome, consulta b, prueba rango vacío. Inspecciona que no se sobrescriba el primer estado.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

Modelo serial; no RLS ni garantías concurrentes distribuidas. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
