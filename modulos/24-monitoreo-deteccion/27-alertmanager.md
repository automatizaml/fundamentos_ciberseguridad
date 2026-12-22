# Lección 27 — Alertmanager: grouping, routing, inhibición, silencios y canal

[Índice](README.md) · [Anterior](26-reglas.md) · [Siguiente](28-grafana.md)

## Desarrollo técnico

Prometheus genera estados, Alertmanager organiza avisos. Caída DB causa muchas alertas downstream; group_by(env,service,alertname) según caso. group_wait retrasa primera para agrupar, group_interval actualizaciones, repeat_interval repetición. Routing tree matchers, continue y herencia. Inhibición suprime notificación subordinada si raíz y labels equality definidos; silencio por ventana/matchers con dueño/expiry/auditoría. No elimina alerta de origen ni historia. agrupacion.py ServiceDown→Latency mismo env/service; suprime prod/api, no dev/api. No timers/routing real. Labels faltantes pueden coincidir según semántica, exige obligatorios/tests. No inhibir integridad crítica por host down.

Aviso: servicio, entorno, severidad, impacto, hora, enlace dashboard/runbook restringido sin token, responder. No datos cliente en chat público. Probar canal caído, receptor duplicado, rotación credencial y resolved. HA reduce riesgos pero puede duplicar/perder según partición; monitor independiente. No automática respuesta destructiva. Config referencia receiver descartable sin destino real. Cierre de alerta no cierre incidente; revalidar causa.

## Práctica y evidencia

- [Laboratorio 22: agrupacion](laboratorios/22-agrupacion.md) · [Código](codigo/agrupacion.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R727, R726, R719 en el [catálogo de fuentes](../../docs/referencias.md).
