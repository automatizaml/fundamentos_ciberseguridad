# Lección 19 — Prometheus: targets, scrape, service discovery, relabel y staleness

[Índice](README.md) · [Anterior](18-metricas.md) · [Siguiente](20-promql.md)

## Desarrollo técnico

Prometheus habitualmente pull HTTP a targets de configuración/discovery. scrape config: job, interval, timeout, ruta, scheme, auth, relabel. Target relabel antes scrape para seleccionar/reescribir, metric_relabel antes ingesta. Drop no control acceso; datos sensibles no llegar exporter. Endpoints de control privados; no admin API innecesaria. up=1 scraper obtiene/procesa respuesta, no salud de dependencias. up=0 scrape falla; target sale de configuración → serie ausente, no 1 ni 0. Distingue target no descubierto, scrape fallido, label alterado, métrica omitida, sample limit, timeout y regla vacía. Timeout cabe intervalo. Monitor externo para caída de Prometheus.

TSDB local WAL y bloques; capacidad/retención/recuperación según series, samples, churn, snapshots/disco. Réplicas scraper duplican si agregadas sin dedup; remote_write cola/lag. Almacenar backend no asegura delivery. N series ×86400/interval muestras/día; 6000 series,15s: 34,56M/día, overhead variable. Evalúa memoria/queries. Exposicion.py y configs no Prometheus; promtool check y staging. Diagnóstico revisa targets y última muestra antes de tocar dashboard. Detectar cambio de etiqueta como ruptura de continuidad de serie.

## Práctica y evidencia

- [Laboratorio 15: exposicion](laboratorios/15-exposicion.md) · [Código](codigo/exposicion.py)
- [Laboratorio 31: watchdog](laboratorios/31-watchdog.md) · [Código](codigo/watchdog.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R712, R717, R718, R719 en el [catálogo de fuentes](../../docs/referencias.md).
