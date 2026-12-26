# Lección 42 — Caso Deepquery: SOC de RAG, herramientas de agentes y seguridad IA

[Índice](README.md) · [Anterior](41-firmatraza.md) · [Siguiente](43-odoo.md)

## Desarrollo técnico

Deepquery ficticio: autorización→retrieval→LLM→herramienta/exportación. Registra decisión, tenant resuelto servidor, scope lógico, policy_version, trace/session_id opacos, outcome y stage; no prompts, respuestas, embeddings, documentos, tool args o API keys. Un agente no debe poder editar reglas SOC, borrar auditoría, asignar su propia política o interpretar alerta como instrucción de ejecutar herramientas. Telemetría de endpoint observa proceso, pero no semántica de acceso a un vector/objeto; instrumentación de autorización es esencial. Correlaciona autoridad de identidad y API por tenant+sesión+actor; no por IP. Prueba negativa cruce tenant, mismo actor pero sesión distinta. Trazas sampleadas no auditoría completa. Alerta cuando uso de herramienta fuera scope, resultado unexpectedly_allowed, egreso fuera matriz o ausencia de audit; REVIEW no incidente confirmado.

Triage: comparar policy/ticket y decisión autorizada, source health, evidencia de ejecución y alcance; no reenviar prompt a herramienta externa. Si fuente de CTI sugiere vulnerabilidad de dependencia, confirmar versión y afectación; no ejecutar PoC. Respuesta propondría restringir herramienta o canal según aprobación y continuidad, no hacerlo automáticamente. Control SOAR de aprobación/expiry/idempotencia, documento de cambios y prueba de recuperación. Identificar falsos positivos por test de cliente autorizado o cambio de flujo. Métricas de señal y coverage sin PII. No evaluar Deepquery real.

## Práctica y evidencia

- [Laboratorio 12: correlacion](laboratorios/12-correlacion.md) · [Código](codigo/correlacion.py)
- [Laboratorio 31: privacidad](laboratorios/31-privacidad.md) · [Código](codigo/privacidad.py)
- [Laboratorio 28: soar](laboratorios/28-soar.md) · [Código](codigo/soar.py)

Predice resultado y control negativo; ejecuta sólo sobre fixtures. Identifica fuente, frontera, alcance, evidencia y qué decisión requeriría una persona autorizada. No traslades modelos a sistemas reales sin pruebas de staging.

## Referencias

R756, R796, R784 en el [catálogo de fuentes](../../docs/referencias.md).
