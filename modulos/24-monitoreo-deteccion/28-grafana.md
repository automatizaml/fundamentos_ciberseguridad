# Lección 28 — Grafana: dashboards, variables, permisos y diagnóstico

[Índice](README.md) · [Anterior](27-alertmanager.md) · [Siguiente](29-loki.md)

## Desarrollo técnico

Dashboard guía síntoma→causa, no 100 gauges. Fila salud SLI, volumen, error, p95, no-data; dependencia DB/pool/worker/storage/cola; CPU/RSS/cgroup/IO/disco; auditoría/seguridad rechazos, cambios y salud ingestión. Unidad/eje/ventana/denominador, anotación release, enlace runbook. Curvas simultáneas no causalidad. Dashboard variable filtro presentación: acceso datasource puede consultar otras series según backend; no aislar tenants con variable. Auth, roles, folders/datasource según edición, secrets, red. SSO/MFA si aplica, provisioning versionado sin passwords. Anónimo/share/snapshots/external image revisar.

JSON referencia UID ficticio y métricas aula, no dashboard probado. No Data/Error distinct, elegir política sin ocultar pérdida ni spam por caída fuente. Vacío no cero. Ratio con volumen; agregado global oculta servicio crítico. Staging lector restringido, scope y error datasource, restaurar definición versionada y comparar crudo. Un panel bien hecho permite decidir primera acción y criterio de escalamiento, no promete causa exacta.

## Práctica y evidencia

- [Laboratorio 17: slo](laboratorios/17-slo.md) · [Código](codigo/slo.py)
- [Laboratorio 21: alerta](laboratorios/21-alerta.md) · [Código](codigo/alerta.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R729, R730, R694 en el [catálogo de fuentes](../../docs/referencias.md).
