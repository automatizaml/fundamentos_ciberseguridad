# Laboratorio 05 — EPS y dimensionamiento

[Índice](../README.md) · [Teoría](../09-dimensionamiento.md) · [Código](../codigo/capacidad.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar eps y dimensionamiento con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

Multiplica EPS por bytes y segundos/días, factor y réplicas, divide por fracción utilizable.

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py capacidad
python3 -B -m unittest discover -s tests -p test_siem26.py -k Capacidad -v
~~~

Salida observada (JSON reindentado):

~~~json
{
  "indexed_gb": 311.04,
  "provisioned_gb": 388.8,
  "raw_gb": 129.6
}
~~~

La clase Capacidad prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Cambia a 10EPS,800B,14d,factor1.2,0 réplica,reserva25%; compara 15,48GB. Prueba reserva1 rechazada.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

GB decimales; no benchmark, excluir OS/backups/merges y medir factor. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
