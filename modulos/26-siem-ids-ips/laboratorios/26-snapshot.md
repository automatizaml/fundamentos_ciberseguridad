# Laboratorio 26 — Backup y restauración SQLite

[Índice](../README.md) · [Teoría](../13-retencion.md) · [Código](../codigo/snapshot.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar backup y restauración sqlite con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

API backup desde conexión origen con commit a destino separado, PRAGMA integrity_check y select.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py snapshot
python3 -B -m unittest discover -s tests -p test_siem26.py -k Snapshot -v
~~~

Salida observada (JSON reindentado):

~~~json
{
  "integrity": true,
  "rows": [
    [
      42
    ]
  ]
}
~~~

La clase Snapshot prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Modifica sólo origen tras copiar, compara destino anterior; explica RPO.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No snapshot indexer/manager ni restore de servicios. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
