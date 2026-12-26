# Laboratorio 12 — Baseline FIM de bytes propios

[Índice](../README.md) · [Teoría](../21-fim.md) · [Código](../codigo/fim.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar baseline fim de bytes propios con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

manifest hash, diff compara claves y valores, distingue nuevo/faltante/modificado.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py fim
python3 -B -m unittest discover -s tests -p test_siem26.py -k Fim -v
~~~

Salida observada (JSON reindentado):

~~~json
{
  "changed": [
    "a"
  ],
  "missing": [
    "b"
  ],
  "new": [
    "c"
  ]
}
~~~

La clase Fim prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Añade otro nombre con iguales bytes; compara interpretación, sin leer filesystem ajeno.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No owner/mode/mtime, actor ni FIM del producto. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
