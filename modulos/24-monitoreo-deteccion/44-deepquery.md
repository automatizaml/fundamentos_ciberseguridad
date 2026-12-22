# Lección 44 — Caso Deepquery: RAG, trazabilidad y seguridad de agentes

[Índice](README.md) · [Anterior](43-firmatraza.md) · [Siguiente](45-odoo.md)

## Desarrollo técnico

Latencia RAG autorización/retrieval/ranking/embeddings/LLM/streaming. Duración/error por etapa, tokens/consumo agregado, cola ingesta, freshness índice, rechazos y tool permitida/denied. Nunca prompt, respuesta, documentos, embeddings, tool args, API keys en logs/trazas. Trace ID no autorización; correlaciona con IDs mínimos y policy version. Parser falla por tipo/capacidad, vector rezago, consulta no autorizada falla incluso si dependencia 200. SLI TTFT/finalización, retrieval autorizado, ingesta y calidad. No p95 total solamente. Tools paralelo solapan child. Trace sampling no censo de decisiones críticas, audit deny y acción sensible durable. Egreso destinations y tokens agregados sin contenido.

Fixture root120ms y dos spans; worker→db fuera matriz REVIEW, correlacionar deploy/policy sin conectar. Alertas cola sostenida, ingesta caída, auth, egreso, consumo, audit. Guardrails/rate limits M20/M23 preventivos, monitor no sustituye. OTel collector/backend separado agente IA, agente no edita registros/reglas. Caso sin resultados por ACL correcto vs problema recuperación: observar decisión sin recuperar documento ajeno. Proponer panel y prueba de acceso/no-data.

## Práctica y evidencia

- [Laboratorio 24: trazas](laboratorios/24-trazas.md) · [Código](codigo/trazas.py)
- [Laboratorio 27: flujo](laboratorios/27-flujo.md) · [Código](codigo/flujo.py)
- [Laboratorio 17: slo](laboratorios/17-slo.md) · [Código](codigo/slo.py)

Predice el resultado y una condición negativa. Explica qué frontera, unidad de medida, fuente y tipo de evidencia estás comprobando. No infieras funcionamiento de un servicio real a partir del modelo.

## Referencias

R742, R743, R745, R752 en el [catálogo de fuentes](../../docs/referencias.md).
