# Lección 39 — Impacto de propuestas de contención, dependencias y continuidad operacional

[Índice](README.md) · [Anterior](38-ledger.md) · [Siguiente](40-privacidad.md)

## Desarrollo técnico

Aislar un host o retirar acceso puede reducir propagación pero interrumpir servicios críticos. En aplicaciones multitenant, detener DB compartida afecta todos tenants; revocar rol común afecta workers y backups. Decisión no depende de un único score. Identifica dependencia y blast radius: entradas DNS/proxy, DB, storage, workers, IAM, monitor, backup, canal administración, rollback. Revisa rutas alternativas, RPO/RTO y autoridad (M23). No ejecutar reglas de firewall, detener hosts ni cortar red de producción como práctica. Usa matriz lógica y simula. segmentacion.py REQUIRED={api→db,agent→manager,monitor→api}; propuesta remove api→db marca REVIEW_DEPENDENCIES; remove test→test PROPOSAL_ONLY. No prueba red ni garantiza seguridad aunque no detecte dependencia, universo incompleto. Una propuesta que afecta monitor implica necesidad de evidencia independiente.

Ejemplo SOAP/Odoo con DB y filestore: antes de acción disruptiva confirmar backup recuperable, impacto cron/nómina y comunicación; si situación crítica escalar inmediatamente a propietario responsable de respuesta, no esperar cálculo exacto. Anotar alternativas y decisión: evidencia mínima, alcance autorizado, ventana, propietario, rollback/retest. Si dependencia no inventariada, Unknown y revisar. Valida recuperación con servicios sintéticos, no fallas deliberadas. SOAR puede exigir preflight de dependencias y aprobación humana, no ejecutar comandos. Registrar resultado real si posteriormente autorizado; en aula sólo propuesta simulada.

## Práctica y evidencia

- [Laboratorio 30: segmentacion](laboratorios/30-segmentacion.md) · [Código](codigo/segmentacion.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R756, R758, R788 en el [catálogo de fuentes](../../docs/referencias.md).
