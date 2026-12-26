# Laboratorio 20 — Matriz hipótesis/fuente

[Índice](../README.md) · [Teoría](../03-estrategia.md) · [Código](../codigo/cobertura.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar matriz hipótesis/fuente con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

Expected es inventario, observed true/false/ausente → VISIBLE/BLIND/UNKNOWN.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py cobertura
python3 -B -m unittest discover -s tests -p test_siem26.py -k Cobertura -v
~~~

Salida observada (JSON reindentado):

~~~json
{
  "app": "VISIBLE",
  "db": "UNKNOWN",
  "net": "BLIND"
}
~~~

La clase Cobertura prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Añade fuente db a expected sin observed; diferencia evidencia de ausencia y falta de medición.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No consulta red ni inventario real. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
