# Laboratorio 11 — Frecuencia por identidad y ventana

[Índice](../README.md) · [Teoría](../19-frecuencia.md) · [Código](../codigo/ventanas.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar frecuencia por identidad y ventana con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

Ordena por t,id, dedup por tenant/actor/id y retiene dentro de seconds; hit al N exacto.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py ventanas
python3 -B -m unittest discover -s tests -p test_siem26.py -k Ventanas -v
~~~

Salida observada (JSON reindentado):

~~~json
{
  "window19": [],
  "window20": [
    [
      [
        "a",
        "x"
      ],
      20,
      [
        "0",
        "1",
        "2"
      ]
    ]
  ]
}
~~~

La clase Ventanas prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

t=0,10,20 con 20 vs19; cambia actor o tenant y repite ID.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No semántica exacta same_field, cooldown ni state duradero. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
