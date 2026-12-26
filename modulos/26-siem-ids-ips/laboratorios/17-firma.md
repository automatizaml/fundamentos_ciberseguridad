# Laboratorio 17 — Marcador positivo y control

[Índice](../README.md) · [Teoría](../29-reglas-suricata.md) · [Código](../codigo/firma.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar marcador positivo y control con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

match bytes del marker sobre payloads de parser PCAP.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py firma
python3 -B -m unittest discover -s tests -p test_siem26.py -k Firma -v
~~~

Salida observada (JSON reindentado):

~~~json
[
  true,
  false
]
~~~

La clase Firma prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Prueba control y vacío, varía marcador en memoria. Contrasta SID de archivo con búsqueda modelo.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No header/buffer/app-layer/Suricata. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
