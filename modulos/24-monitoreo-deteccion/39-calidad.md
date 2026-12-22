# Lección 39 — Calidad, cobertura, freshness y canarios end-to-end

[Índice](README.md) · [Anterior](38-red-deteccion.md) · [Siguiente](40-evaluacion.md)

## Desarrollo técnico

EPS sin esperado sólo volumen. Fuentes controladas compara secuencias, duplicados, huecos. Otras estima cobertura inventario/requisitos. Freshness desde evento esperado/heartbeat, no log arbitrario; latencia ingestión-origen corregida reloj. Parsing errors, rejects, drops, queue age, schema version como métricas. calidad.py esperado4 visto [a,a,b] now100: únicos2, coverage50%, duplicates1, missing2, último97→fresh límite10. Fresh no completo. Fuente silenciosa normal heartbeat. Watchdog independiente evento canario atraviesa colector/storage/query/regla/receptor; no secretos/tráfico real. Definir SLO ingestión p.ej. 99% críticos ≤60s medido por canario + cobertura. Backfill puede recuperar coverage final sin latency.

No-data incidente observabilidad según criticidad, no imputar cero. Por source inventariada, cardinalidad. Ensaya cambio config y restore colector staging. Modelo calidad usa universo conocido, no prueba totalidad logs real. Distingue parser invalidos vs descartes cuota; ambos impiden detección. Medir completitud de eventos críticos no cantidad de bytes; fuente que genera menos logs legítimos no falla. Reconciliar ventana y zona temporal.

## Práctica y evidencia

- [Laboratorio 28: calidad](laboratorios/28-calidad.md) · [Código](codigo/calidad.py)
- [Laboratorio 31: watchdog](laboratorios/31-watchdog.md) · [Código](codigo/watchdog.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R692, R695, R726, R731 en el [catálogo de fuentes](../../docs/referencias.md).
