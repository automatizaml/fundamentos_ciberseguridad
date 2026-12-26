# Laboratorio 33 — SIEM de aula extremo a extremo

[Índice](../README.md) · [Teoría](../44-proyecto.md) · [Código](../codigo/integrador.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar siem de aula extremo a extremo con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

parse, binding, normalize, SQLite, rule, group, tenant query y PCAP, salud. Reconciliación intentos.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py integrador
python3 -B -m unittest discover -s tests -p test_siem26.py -k Integrador -v
~~~

Salida observada (JSON reindentado):

~~~json
{
  "alerts": 3,
  "counts": {
    "CONFLICT": 1,
    "DUPLICATE": 1,
    "INSERTED": 5,
    "REJECTED": 2
  },
  "groups": 2,
  "marker": [
    true,
    false
  ],
  "pcap_packets": 2,
  "sensor_gap": "BLIND",
  "tenant_a_rows": 4
}
~~~

La clase Integrador prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Agrega a copia temporal envelope nuevo tenant a permitido; recalcula insert, alertas. Prueba conflicto de tenant y documenta.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No conexión, Wazuh, Suricata ni indexer reales. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
