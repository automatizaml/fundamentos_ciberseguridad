# Laboratorio 01 — Contrato de identidad y procedencia

[Índice](../README.md) · [Teoría](../04-contrato.md) · [Código](../codigo/eventos.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar contrato de identidad y procedencia con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

Normaliza fecha y binding; ID hash del tenant/sensor/event_id, hash del payload independiente; el mismo id con contenido distinto debe producir mismo ID y otro hash.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py eventos
python3 -B -m unittest discover -s tests -p test_siem26.py -k Eventos -v
~~~

Salida observada (JSON reindentado):

~~~json
{
  "record": {
    "asset": "host",
    "id": "ea3ee40b16ade4962a23f0f1a02e3a06de5a7f0da1d101903f79552a29d65516",
    "kind": "auth",
    "outcome": "denied",
    "payload_hash": "1ae0c832b162bb62e1e0821fb456a72b266cbb6c36d9a1827085216abb66e1c6",
    "received": "2026-12-26T12:00:00+00:00",
    "sensor": "s",
    "source": "app",
    "tenant": "a",
    "timestamp": "2026-12-26T12:00:00+00:00"
  },
  "same_hash": false,
  "same_id": true
}
~~~

La clase Eventos prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Cambia únicamente outcome, luego tenant de origen; comprueba que la divergencia de binding se rechaza, no se recupera del JSON.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No autenticación, epoch ni ECS completos. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
