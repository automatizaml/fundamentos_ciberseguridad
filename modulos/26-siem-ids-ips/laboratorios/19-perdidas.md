# Laboratorio 19 — Delta y ratio de pérdida

[Índice](../README.md) · [Teoría](../33-perdidas.md) · [Código](../codigo/perdidas.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar delta y ratio de pérdida con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

Compara contadores misma época, detecta reset, ratio disjunto handled+dropped.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py perdidas
python3 -B -m unittest discover -s tests -p test_siem26.py -k Perdidas -v
~~~

Salida observada (JSON reindentado):

~~~json
{
  "delta": {
    "n": 5
  },
  "ratio": 0.1,
  "reset": null
}
~~~

La clase Perdidas prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Cambia prev10 cur1 y ambos0; no informar negativo ni 0% sin denominador.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No semántica universal stats Suricata. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
