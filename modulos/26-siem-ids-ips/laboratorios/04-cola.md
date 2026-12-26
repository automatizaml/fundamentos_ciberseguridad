# Laboratorio 04 — Capacidad de buffer y pérdida

[Índice](../README.md) · [Teoría](../08-colas.md) · [Código](../codigo/cola.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar capacidad de buffer y pérdida con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

Admite hasta capacidad libre, cuenta pérdida, drena con service y verifica conservación.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py cola
python3 -B -m unittest discover -s tests -p test_siem26.py -k Cola -v
~~~

Salida observada (JSON reindentado):

~~~json
[
  {
    "lost": 4,
    "pending": 3,
    "processed": 2
  },
  {
    "lost": 4,
    "pending": 1,
    "processed": 4
  },
  {
    "lost": 4,
    "pending": 0,
    "processed": 5
  }
]
~~~

La clase Cola prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Prueba llegadas 5,5,5 con capacidad5 servicio2; luego ceros hasta drenaje. Calcula a mano y contrasta.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

Modelo discreto sin variación temporal o latencia de transporte. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
