# Lección 37 — SOAR: orquestación segura, dry-run, aprobación y límites de automatización

[Índice](README.md) · [Anterior](36-decisiones.md) · [Siguiente](38-ledger.md)

## Desarrollo técnico

SOAR integra fuentes, enriquecimiento, tickets y playbooks. Automatiza tareas reversibles/acotadas (dedup, agregar contexto MINIMO, abrir propuesta, notificar buzón de prueba), no debe otorgarse permisos amplios a proceso que interpreta logs de origen no confiable. Inputs de alerta son datos, no instrucciones; validar schema, scope y función autorizada. Aprobación separada para cambios disruptivos, owner distinto, caducidad, rollback y verificación. Autenticación y RBAC del aprobador reales; un string "approved" no autoridad. No responder automáticamente porque indicador aparece en feed. Idempotency key vinculada a caso, acción, target, versión y expiry; retry de petición remota podría ejecutar dos veces, usar protocolo y reconciliación.

soar.py Planner valida id, scope, kind=containment_proposal, solicitante/aprobador distintos, ventana issued≤now<expires, rollback y owner. Return RECORDED_DRY_RUN exclusivamente; replay DUPLICATE, actor igual DENY_APPROVAL, expiry EXPIRED. No API, orden de acciones, comandos ni datos reales. Concurrency y persistencia se estudian en acciones.py; planner memoria no durable. En real SOAR pipeline transactional outbox, blast radius máximo, least privilege, control stop y revisión de cambios. Si un playbook falla en mitad, estado no equivale a revertido; inspeccionar resultado y compensación autorizada. Allowlists de capacidad, no ejecutar texto de logs. Canal de prueba sin personas, sin envío de datos externos. Active Response no habilitada.

## Práctica y evidencia

- [Laboratorio 28: soar](laboratorios/28-soar.md) · [Código](codigo/soar.py)
- [Laboratorio 29: acciones](laboratorios/29-acciones.md) · [Código](codigo/acciones.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R782, R756, R759 en el [catálogo de fuentes](../../docs/referencias.md).
