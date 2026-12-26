# 35. Métricas de respuesta, recuperación y calidad de evidencia

[Índice](README.md) · [Código relacionado](codigo/metricas.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

MTTD/MTTA/MTTR son ambiguos sin inicio/fin. Definir detección−inicio conocido, reconocimiento−detección, resolución/recuperación−inicio indisponibilidad según objetivo. Inicio del incidente puede ser desconocido (no inventar); reportar n y unknown. Promedio puede ocultar colas; mostrar mediana/p95 según muestra y ventana, clases prioridad separadas. RTO/RPO objetivo no período real; comparar por caso. Observaciones sin timestamps válidos se conservan como desconocidas, no 0s.

Modelo times: si detected/acknowledged faltan o ack<detect, unknown; media y máximo de válidos, n. Caso T12:00, ack12:01→60s; otro sin ack unknown. No inferir tiempo de respuesta real desde dataset pequeño. Métricas operativas: cobertura de fuentes esperadas, ratio evidencias verificadas, conflictos/duplicados, casos con causa raíz y retest, backlog/edad, restore probados y RPO/RTO cumplidos por clase. No premiar número de incidentes cerrados si evidencia insuficiente. Un "tiempo bajo" con cierres prematuros aumenta riesgo. Medir calidad de reporte y decisiones de reapertura.

Criterio de mejora: baseline, acción, dueño, fecha, métrica y prueba de eficacia. En piloto SIEM M26, medir desde señal canario hasta índice/caso para investigar lag, no sólo regla. Pregunta: si MTTA sube tras detectar más fuentes ¿empeoró equipo o cambió población? Reportar denominadores y contexto.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con metricas.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
