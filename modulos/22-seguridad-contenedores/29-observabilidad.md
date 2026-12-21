# 29. Logs, eventos, stats, límites, OOM y diagnóstico de incidentes

[Índice](README.md) · [Anterior](28-salud.md) · [Siguiente](30-backup.md)

**Objetivo observable:** explicar el mecanismo y sus límites; proyecta eventos por release con campos permitidos y tiempo válido.

La evidencia runtime puede provenir del daemon, kernel, cgroup, aplicación, proxy, DB y registro. Un log de contenedor puede contener stdout/stderr con datos personales, cabeceras, credenciales o prompts; no volcar globalmente docker inspect, env o logs a tickets. Proyecta release (digest), servicio, timestamp UTC, identificador de solicitud y status mínimos. Si un evento no tiene contexto suficiente, marca cobertura. El laboratorio telemetria filtra por release y servicios permitidos, status/tiempo y omite MESSAGE; no lee daemon.

El logging driver define almacenamiento y rotación; el driver json-file por defecto en determinados entornos puede no rotar sin opciones, local driver tiene comportamiento distinto. Verifica configuración efectiva y límites del daemon/servicio; no cambies driver global para resolver disco en producción sin revisar impacto y cómo se recrean contenedores. Estimar 2 GB/día por servicio × 5 servicios × 7 días = 70 GB previo compresión/overhead. Si VPS tiene 80 GB con DB y WAL, esa política es insostenible. Considera cuota, pérdida de eventos, envío remoto, retención apropiada, alertas de bytes e inodos. Logs de auditoría de firma deben tener política separada; nunca confundir rotación de debug con preservación de evidencia.

Síntoma OOMKilled=true en estado del contenedor: contrasta memoria y eventos cgroup, límites, concurrencia, peak, métricas DB; distinguir kill por kernel, salida de app y reinicio manual. Un CPU elevado y timeout pueden responder a cuota, IO o pool. Docker stats snapshot es instantáneo y porcentajes dependen de definición; registra unidades, tendencia y workload. No matar contenedor ajeno ni usar prune. Antes de aislar host por posible incidente, coordina con owner y preserva evidencias sin introducir más riesgo. Módulos 24–27 expandirán monitoreo/forense.

## Consolidación práctica

Realiza el [laboratorio 21](laboratorios/21-telemetria.md) con [código original](codigo/telemetria.py). Evento de otra release queda fuera, timestamp negativo rechazado; no exporta message. ¿Qué observación falta para validar el control en un runtime real? Registra resultado y evidencia faltante.

**Lecturas primarias:** R568, R569, R537, en [referencias](../../docs/referencias.md).
