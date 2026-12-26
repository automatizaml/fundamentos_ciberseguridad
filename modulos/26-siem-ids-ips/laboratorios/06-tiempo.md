# Laboratorio 06 — Tardanza y reloj

[Índice](../README.md) · [Teoría](../06-tiempo.md) · [Código](../codigo/tiempo.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar tardanza y reloj con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

utc normaliza fecha con zona; bucket floor(ts/window), lag y frontera de tardanza explícitos.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py tiempo
python3 -B -m unittest discover -s tests -p test_siem26.py -k Tiempo -v
~~~

Salida observada (JSON reindentado):

~~~json
{
  "bucket": 1798286400,
  "lag": 90.0,
  "state": "LATE"
}
~~~

La clase Tiempo prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Compara llegada 12:01:29 vs 12:01:30; timestamp sin zona y recepción anterior.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No watermark distribuido ni orden causal. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
