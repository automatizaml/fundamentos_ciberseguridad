# Lección 42 — Caso Deepquery: RAG, identidad de workloads, datos y egreso

[Índice](README.md) · [Anterior](41-firma.md) · [Siguiente](43-odoo.md)

~~~text
usuario -> edge -> API/auth -> retriever -> vector store privado
upload -> cuarentena -> indexador -> metadata/objeto
LLM connector -> proveedor autorizado (TLS + cuota)
auditor -> logs de ids/resultados sin texto; backup docs+ACL
~~~
Indexador procesa material potencialmente no confiable; limita recursos del host y revisa VM separada si kernels/domino requieren. Un RAG comparte corpus y vector store, pero autorización pré-ranking y filtros metadata son requisitos de aplicación; IAM cloud/bridge sólo acota canal. Documentos, embeddings, prompts, respuestas y logs pueden transportar información personal; define minimización, clasificación, residencia y proveedor de IA por contrato. No enviar datos reales al laboratorio. Conector LLM accede únicamente a destino autorizado por rol, presupuesto, TLS y aplicación; no permitir que herramienta/agente use red/creación recursos arbitrarios. Aislar credenciales y funciones de administración de documentos. Si modelo externo no soporta requisito de datos, evalúa alternativa con capacidad e implicancias, no prometer seguridad sólo por VPS local.

Ejemplo técnico: 100 tenants, cuota de jobs y tamaño de documento; si cada job lee 20 MB y 10 concurrentes, ~200 MB solo buffers antes de parser/embedding. Guarda presupuesto de CPU/RAM/tokens/tasa y cola. El costo de LLM puede variar por entrada/salida/cache, no equiparar alertas consumo cloud con token billing. Diseña backups de fuente+ACL/version de embedding, índices reconstruibles si RTO permite y query coherente; restore verifica documentos A/B, permisos y frescura. El modelo egreso permite worker→llm-aula 443 con TLS true, DB no. No es firewall ni verificador TLS.

## Práctica y evidencia

- [Laboratorio 12: egreso](laboratorios/12-egreso.md) · [Código](codigo/egreso.py)
- [Laboratorio 13: metadatos](laboratorios/13-metadatos.md) · [Código](codigo/metadatos.py)
- [Laboratorio 18: rotacion](laboratorios/18-rotacion.md) · [Código](codigo/rotacion.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R602, R630, R650 en el [catálogo de fuentes](../../docs/referencias.md).
