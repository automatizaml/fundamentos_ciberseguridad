# Laboratorio 15 — Proyección de EVE

[Índice](../README.md) · [Teoría](../31-eve.md) · [Código](../codigo/eve.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar proyección de eve con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

Lee JSON de fixture, convierte flow_id entero exacto a string con sensor/epoch, valida IP/alert y excluye payload.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py eve
python3 -B -m unittest discover -s tests -p test_siem26.py -k Eve -v
~~~

Salida observada (JSON reindentado):

~~~json
{
  "action": "allowed",
  "dest_ip": "192.0.2.20",
  "event_type": "alert",
  "key": [
    "net",
    "boot1",
    "9007199254740993"
  ],
  "sid": 1000260,
  "src_ip": "192.0.2.10",
  "timestamp": "2026-12-26T12:00:00+00:00"
}
~~~

La clase Eve prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Añade payload ficticio y cambia epoch; comprueba clave distinta. Pasa flow_id float y rechazo.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No EVE nativo ni todos tipos, stats se trata por otro perfil. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
