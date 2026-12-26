# Laboratorio 25 — Checkpoint y reanudación

[Índice](../README.md) · [Teoría](../12-bulk.md) · [Código](../codigo/replay.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar checkpoint y reanudación con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

resume devuelve slice y siguiente offset de secuencia fija, comprueba límites.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py replay
python3 -B -m unittest discover -s tests -p test_siem26.py -k Replay -v
~~~

Salida observada (JSON reindentado):

~~~json
[
  [
    2
  ],
  2
]
~~~

La clase Replay prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Repite offset anterior y registra duplicado; offset final produce [] y fuera falla.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No durable checkpoint, ACK o entrega distribuida. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
