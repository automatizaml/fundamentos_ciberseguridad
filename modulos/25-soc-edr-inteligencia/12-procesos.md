# Lección 12 — Árbol de procesos: identidad, parent-child, PID reuse y causalidad

[Índice](README.md) · [Anterior](11-sensor.md) · [Siguiente](13-fuentes.md)

## Desarrollo técnico

PID se recicla; en Windows Sysmon ProcessGuid y en EDR identificadores contexto ayudan. Linux PID+boot+inicio puede identificar generación con límites. Parent-child indica relación de creación observada, no necesariamente causa y no prueba identidad de usuario; proceso puede terminar y pipeline perder eventos. Un árbol puede ser incompleto por sampling, reinicio o host distinto. Evita unir por PID solo o por imagen de ejecutable. No registrar argumentos de procesos indiscriminadamente, pueden contener secrets. Para investigación privilegiada usa datos mínimos y fuente autorizada.

procesos.py crea h1/b1/p1 service (PID10), p2 worker PID11, p3 helper PID10 posterior. El PID repetido no colisión porque referencia ID. Recorrido p3→p2→p1 con scope host+boot, parent ausente devuelve complete=False, ciclo/parent posterior rechazado. En real clocks diversos, timestamps imprecisos y dependencia async; parent posterior puede ser inconsistencia de fuente a investigar. Normaliza campos source, host, boot, process_ref, parent_ref, pid, start, image identifier, signer status si disponible, outcome; no asumir Sysmon boot ID nativo de plantilla, debe enriquecer. Ejercicio eliminar padre, cambiar boot y probar imposibilidad de conclusión. Comparar comportamiento con baseline/ticket, no declarar malicioso por nombre. El análisis de árbol usa únicamente filas sintéticas.

## Práctica y evidencia

- [Laboratorio 08: procesos](laboratorios/08-procesos.md) · [Código](codigo/procesos.py)
- [Laboratorio 09: normalizar](laboratorios/09-normalizar.md) · [Código](codigo/normalizar.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R764, R769, R770 en el [catálogo de fuentes](../../docs/referencias.md).
