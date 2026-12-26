# Laboratorio 10 — Evaluador atómico de perfil

[Índice](../README.md) · [Teoría](../18-reglas-wazuh.md) · [Código](../codigo/reglas.py) · [Pruebas](../tests/test_siem26.py)

**Objetivo:** comprobar evaluador atómico de perfil con ejemplo reproducible, interpretar positivo y negativo y explicar límites. Alcance local, datos sintéticos, Python 3.12.16 (probado), sin red/servicios. Desde raíz del módulo.

## Mecanismo

Comprueba source/kind/outcome; deny app →100260; EVE alert → señal modelo 100262 (mismo ID de aula, no misma semántica).

## Ejecución y evidencia

~~~bash
python3 -B codigo/demo.py reglas
python3 -B -m unittest discover -s tests -p test_siem26.py -k Reglas -v
~~~

Salida observada (JSON reindentado):

~~~json
[
  {
    "id": 100260,
    "level": 5,
    "reason": "denial observed"
  },
  null
]
~~~

La clase Reglas prueba condiciones positivas y negativas (según el caso, un mecanismo de copia que compara contenido). Leer cada assert; resultado distinto de la salida no necesariamente es falla si se cambia input, pero un test de contrato que no pasa exige revisión. No repetir invocaciones en producción.

## Modifica y comprueba

Cambia fuente a app allowed/host alerta y verifica no match; explica diferencia entre criterio cerrado y motor.

1. Trabaja en copia del archivo y conserva fixtures originales.
2. Cambia sólo el parámetro/caso indicado, predice salida antes de ejecutar.
3. Registra comando, entradas mínimas, resultado, explicación, una observación que refutaría la hipótesis.
4. Repite regresión y restaura copia; no cambiar políticas reales.

## Límite y recuperación

No emulación Wazuh ni mapeo de severidad. Valida SID antes de aplicar la regla nativa 100262. Si la ejecución falla, comprobar directorio, versión y datos de aula; no recurrir a privilegios o instalaciones no autorizadas. SQLite/PCAP trabajan memoria o archivos propios nuevos; revertir únicamente copia de aula.
