# 41. Caso Deepquery: RAG y agentes IA sin volcar contenido

[Índice del módulo](README.md) · [Código relacionado](codigo/privacidad.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia y formular una prueba positiva y negativa de caso deepquery: rag y agentes ia sin volcar contenido. **Prerrequisito:** M24-M25 y las secciones anteriores.

RAG incluye API, auth, vector store, retrieval, modelo y herramientas. Auditoría conoce autorización, política, tenant, tipo herramienta, resultado y referencia mínima. No prompts/chunks/documentos/embeddings/outputs. TLS hacia proveedor no deja contenido en IDS; detección semántica en app. SIEM complementa autorización.

Hipótesis A: denegados crecen por bug binding, ACL actualizada o abuso; reason_code, namespace, policy_version, antes/después. B: herramienta escribe pero falta aprobación; expediente, no asumir ataque. C: cero denegaciones durante outage; salud independiente. Egress por destino categorizado/volumen permitido sin payload.

Qdrant/Postgres logs infraestructura y fallos permisos no auditoría retrieval. No SQL con PII. n8n no execution payload; registrar flujo/estado/herramienta categorizada/versión/request_id. Separar operadores automatización de SOC.

Taller cuatro acciones ALLOWED/DENIED/UNKNOWN; contrato y regla; clave extra sintética excluida por allowlist. Añadir test de campo permitido inesperado. Comparar hechos negocio y señales sistema, documentar qué datos faltan.

## Práctica y comprobación

Consulta los [laboratorios](README.md#laboratorios) y ejecuta la práctica correspondiente a privacidad.py con los datos de aula. Registra resultado, condición que lo refutaría y limitación de la interpretación. Diseña una variación negativa y explica qué estado debe indicar el sistema. No utilizar datos reales ni cambiar infraestructura.

## Fuentes

- R797 — [Wazuh 4.14 Architecture](https://documentation.wazuh.com/4.14/getting-started/architecture.html). Arquitectura clásica y puertos.
- R802 — [Wazuh 4.14 localfile](https://documentation.wazuh.com/4.14/user-manual/reference/ossec-conf/localfile.html). Configuración de recolección.
- R823 — [OpenSearch Query DSL](https://docs.opensearch.org/latest/query-dsl/). Búsqueda y filtros.
