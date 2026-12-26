# 40. Caso Deepquery: ACL, RAG, agentes y reconstrucción

[Índice](README.md) · [Código relacionado](codigo/tenant_restore.py)

**Objetivo:** explicar el mecanismo, interpretar evidencia, formular prueba positiva y negativa, reconocer límites. **Prerrequisito:** M24–26 y lecciones anteriores.

Un RAG conecta corpus documental, indexación, retrieval, modelo, herramientas y autorización. Hallazgo de recuperación denegada puede deberse a error de ACL, índice desactualizado o intento indebido. No recolectar prompts/chunks/embedding/output ni documentos reales. Capturar ID opaco, tenant context, policy/version, tipo herramienta, resultado y request_id. Comparar decisión de backend con logs de control cloud (cambios roles/política) y health. Una alerta de egress no prueba documento filtrado; un log de retrieval allowed no implica acceso legítimo sin validar permiso. Pregunta si hubo cross-tenant y evidencia de impacto; no inventar.

Contención propuesta debe discriminar corpus/herramienta/tenant y evitar interrumpir clientes no afectados; sin conector externo. Preservar evidencia autorizada, evaluar credenciales/proveedor con owner. Reconstrucción de índice RAG desde corpus confiable y ACL verificada tras remediar causa; no restaurar vector index viejo que incluya documentos retirados sin validar política. Index derivado puede reconstruirse, tiempo aumenta RTO. Modelo tenant_restore detecta referencias faltantes o extras, reconcilia tenant/id; no inspecciona embeddings. Validación negativa: a no recupera b, herramienta de escritura denegada sin aprobación, ausencia de salida externa en staging. Registrar diferencias y unknowns. Si causa es bug de binding, prueba de autorización eficaz más importante que sólo reinstalar. No evidencia de sistemas reales.

## Práctica de consolidación

Ejecuta el [laboratorio relacionado](README.md#laboratorios) con tenant_restore.py, datos ficticios. Identifica qué observación se obtiene, qué hipótesis podría refutarla y qué NO se verificó. Conservar versión, entrada mínima, salida y evidencia; no usar activos reales.

## Fuentes

- R835 — [NIST SP 800-61r3 (2025)](https://csrc.nist.gov/pubs/sp/800/61/r3/final). Respuesta integrada a CSF 2.0; sustituye r2.
- R843 — [SWGDE cloud acquisition](https://www.swgde.org/documents/published-complete-listing/23-f-004-best-practices-for-digital-evidence-acquisition-preservation-and-analysis-from-cloud-service-providers/). Procedencia y límites cloud.
- R837 — [NIST SP 800-184 (2016)](https://csrc.nist.gov/pubs/sp/800/184/final). Planificación recuperación.
