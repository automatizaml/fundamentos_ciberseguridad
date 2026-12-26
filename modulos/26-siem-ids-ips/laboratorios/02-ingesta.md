# Laboratorio 02 — Parser JSONL acotado

[Índice](../README.md) · [Teoría](../05-ingesta.md) · [Código](../codigo/ingesta.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar parser jsonl acotado con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

parse itera líneas, mide UTF-8, json.loads con object_pairs_hook, rechaza duplicados y objetos raíz inválidos; guarda errores por posición.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py ingesta
python3 -B -m unittest discover -s tests -p test_siem26.py -k Ingesta -v
~~~

Salida observada (JSON reindentado):

~~~json
[
  [
    [
      1,
      {
        "key": 1
      }
    ]
  ],
  [
    [
      2,
      "ValueError"
    ],
    [
      3,
      "JSONDecodeError"
    ]
  ]
]
~~~

La clase Ingesta prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Añade una línea con objeto válido, una con clave repetida y un array. Reduce límite a 7 bytes y observa carácter multibyte.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No parser streaming de carga hostil; límite se mide tras materializar. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
