# Lección 42 — Meta-monitoring, dead man's switch y respuesta escalonada

[Índice](README.md) · [Anterior](41-capacidad.md) · [Siguiente](43-firmatraza.md)

## Desarrollo técnico

Monitor caído no alerta propia caída. Dead man's switch espera señal periódica end-to-end; si vence alerta independiente. Scrape de Prometheus a sí mismo insuficiente. Heartbeat fuente, ingestión, rule eval, estado Alertmanager, receptor y confirmación. Dominios de fallo/canal externo confiable. Periodicidad y tolerancia jitter. watchdog.py now100, heartbeat98, probe96, limit10 OK; heartbeat80→COLLECTOR_STALE; heartbeat99/probe70→PIPELINE_STALE. Rechaza tiempo futuro. Canario no prueba todas reglas/tenants; control por fuente crítica, señal inocua y TTL. Staging pérdida de destino aula sin afectar real. Mide tiempo ocurrencia→detección→aviso→ack→contención→restore con incertidumbre; MTTD media sesgada por casos no detectados.

Runbook: salud/contexto, confirmar señales independientes, owner/criticidad, registro, preservar evidencia, escalamiento, respuesta autorizada, recuperación. Ausencia no autoriza cambiar firewall, bloquear usuario o reiniciar prod. Revisar silencios expirados y ruta recepción. Control backups probados, expiración TLS y DNS. Retest postdeploy. Sonda prueba de extremo a extremo debe validar recepción final no sólo conexión. Cerrar incidente de monitor tras explicar huecos de evidencia durante caída.

## Práctica y evidencia

- [Laboratorio 31: watchdog](laboratorios/31-watchdog.md) · [Código](codigo/watchdog.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R726, R727, R693, R719 en el [catálogo de fuentes](../../docs/referencias.md).
