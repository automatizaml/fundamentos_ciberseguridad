# Laboratorio 32 — Estados parciales de bulk

[Índice](../README.md) · [Teoría](../12-bulk.md) · [Código](../codigo/bulk.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar estados parciales de bulk con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

Clasifica 2xx/429,502,503,504/otros por item. 409 no se asume duplicado.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py bulk
python3 -B -m unittest discover -s tests -p test_siem26.py -k Bulk -v
~~~

Salida observada (JSON reindentado):

~~~json
{
  "ok": [
    "a"
  ],
  "reject": [
    "c"
  ],
  "retry": [
    "b"
  ]
}
~~~

La clase Bulk prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Prueba lote 201,409,429,400; razona retry y revisión conflicto.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

Sin HTTP; política cerrada, verificar causa/version antes de reintentar. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
