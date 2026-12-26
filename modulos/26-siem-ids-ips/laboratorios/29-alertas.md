# Laboratorio 29 — Agrupar sin perder referencias

[Índice](../README.md) · [Teoría](../36-correlacion.md) · [Código](../codigo/alertas.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar agrupar sin perder referencias con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

Clave tenant,asset,rule,window, conjunto event_id; conserva IDs únicos.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py alertas
python3 -B -m unittest discover -s tests -p test_siem26.py -k Alertas -v
~~~

Salida observada (JSON reindentado):

~~~json
[
  {
    "ids": [
      "e1"
    ],
    "key": [
      "a",
      "h",
      1,
      "12"
    ]
  },
  {
    "ids": [
      "e1"
    ],
    "key": [
      "b",
      "h",
      1,
      "12"
    ]
  }
]
~~~

La clase Alertas prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Mismo id repetido vs tenant diferente; añade otra ventana.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No persistencia ni expediente real. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
