# Laboratorio 07 — Mapping cerrado

[Índice](../README.md) · [Teoría](../10-indices.md) · [Código](../codigo/mapping.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar mapping cerrado con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

Valida claves conocidas y tipos keyword,long,date,ip; descarta overflow signed 64 y bool.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py mapping
python3 -B -m unittest discover -s tests -p test_siem26.py -k Mapping -v
~~~

Salida observada (JSON reindentado):

~~~json
true
~~~

La clase Mapping prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Prueba número en string, flow_id 2^63 como long y como keyword string. Rechaza clave nueva.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No API ni mapping completo de OpenSearch. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
