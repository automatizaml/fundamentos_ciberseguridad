# Laboratorio 31 — Matriz de conectividad

[Índice](../README.md) · [Teoría](../02-arquitectura.md) · [Código](../codigo/topologia.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar matriz de conectividad con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

Set expected-observed y observed-expected, diferencias.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py topologia
python3 -B -m unittest discover -s tests -p test_siem26.py -k Topologia -v
~~~

Salida observada (JSON reindentado):

~~~json
{
  "missing": [
    "manager-indexer"
  ],
  "unexpected": [
    "public-index"
  ]
}
~~~

La clase Topologia prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Incluye entrada public-index no aprobada, retira manager-indexer.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No consulta puertos ni cambia firewall. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
