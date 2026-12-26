# Laboratorio 24 — Matriz TP FP TN FN Unknown

[Índice](../README.md) · [Teoría](../39-metricas.md) · [Código](../codigo/medicion.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar matriz tp fp tn fn unknown con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

Cuenta pares previstos/verdad booleanos, unknown separado, div None si denominador cero.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py medicion
python3 -B -m unittest discover -s tests -p test_siem26.py -k Medicion -v
~~~

Salida observada (JSON reindentado):

~~~json
{
  "fn": 1,
  "fp": 1,
  "precision": 0.5,
  "recall": 0.5,
  "tn": 1,
  "tp": 1,
  "unknown": 1
}
~~~

La clase Medicion prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Prueba (True,None) y dataset vacío; calcula precision/recall manual.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No prevalencia real ni etiquetas automáticas. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
