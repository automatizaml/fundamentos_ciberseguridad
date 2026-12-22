# Lección 36 — Event-time, watermark, ventanas y eventos tardíos

[Índice](README.md) · [Anterior](35-sigma.md) · [Siguiente](37-deteccion-auth.md)

## Desarrollo técnico

Ingest-time SLA pipeline; event-time secuencia tolera out-of-order y reloj. Tumbling60 asigna t=0..59 bin0,60..119 bin60; sliding últimos T por evaluación; session window inactividad. t=20 recibido después t=70, lateness15, watermark55 → late; decidir cuarentena/recompute/corrección. Dedup antes contar. ventana.py max_time y watermark=max-lateness, cierra si end≤watermark. No elimina estado cerrado, no particiones/persistencia. Real watermark por fuente/partición, idle, outliers reloj, memoria y backfill. Futuro corrupto avanza watermark, perder válidos; validar rango. No cerrar incidente por orden incierto.

Auth falla10:00, éxito10:04, revocado10:06; reloj A ±3min, no afirmar exacta respecto B, obtener autoridad. Ventana larga mezcla sesiones, corta pierde secuencia. Medir precision/recall y elegir por hipótesis. Borde inclusivo/exclusivo: auth.py edad≤300; define empate, identidad y dedup. Ordena por t sin resolver empates y supone deduplicado. Real secuencia de fuente, contexto; no causalidad forzada. Prueba late, exactamente watermark y bin cerrado. Nunca interpretar atraso como evento inexistente.

## Práctica y evidencia

- [Laboratorio 26: ventana](laboratorios/26-ventana.md) · [Código](codigo/ventana.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R692, R695, R693 en el [catálogo de fuentes](../../docs/referencias.md).
