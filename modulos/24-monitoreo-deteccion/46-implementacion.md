# Lección 46 — Taller gradual: Prometheus, Grafana, Loki, Alloy y Wazuh

[Índice](README.md) · [Anterior](45-odoo.md) · [Siguiente](47-runbook.md)

## Desarrollo técnico

Fase0 inventario, dueños, clasificación/constraints/SLO. Fase1 eventos mínimos y métricas, pruebas código local. Fase2 aula segregada endpoints privados, Prometheus scrape/rule tests/panel. Fase3 Loki+Alloy límites/rotación. Fase4 Wazuh telemetría seguridad y casos. Fase5 alertas/canarios, retención, backup, auth y negativos. No instalar todo sin objetivo. Referencia config loopback, rules, tests, dashboard JSON, Alloy, Loki, Alertmanager sin receptor real, Sigma; no daemon/CLI aquí. No stack listo prod; revisar versiones, red, storage, auth, TLS y permisos. Sin descargas/puertos publicados. VM desechable propia, contexto verificado, datos sintéticos y sin egress. promtool check config/rules/test rules preflight orientativo. No promover si no validado.

Por fase positivo, negativo, salud, dueño, rollback. Target no responde vs ausente, prueba regla con tiempo, evento benigno recibido backend sin dato cliente. Verificar lector métrica sin acceso log otro tenant. Si preflight falla, detener; no improvisar global. El taller de arquitectura no despliega ningún componente. Comparar alternativa inicial métrica+log mínimo con stack total y requerimientos. Instrumentar salud colector desde otro plano.

## Práctica y evidencia

- [Laboratorio 15: exposicion](laboratorios/15-exposicion.md) · [Código](codigo/exposicion.py)
- [Laboratorio 32: gate](laboratorios/32-gate.md) · [Código](codigo/gate.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R717, R719, R729, R738, R747 en el [catálogo de fuentes](../../docs/referencias.md).
