# Laboratorio 08 — Disposición con hold

[Índice](../README.md) · [Teoría](../13-retencion.md) · [Código](../codigo/retencion.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar disposición con hold con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

Hold prevalece, edad y retención, verificación backup antes de sugerir revisión delete.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py retencion
python3 -B -m unittest discover -s tests -p test_siem26.py -k Retencion -v
~~~

Salida observada (JSON reindentado):

~~~json
[
  "HOLD",
  "VERIFY_BACKUP",
  "REVIEW_DELETE"
]
~~~

La clase Retencion prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Prueba 29 y30 días con hold/no; snapshot sin verificar.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No ejecuta eliminación, legal hold o ISM. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
