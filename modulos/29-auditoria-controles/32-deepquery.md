# 32. Caso Deepquery: auditoría RAG y agentes

[Índice](README.md)

**Objetivo: evaluar seguridad de corpus, retrieval y herramientas.**

## Desarrollo

Separar fuente (documento/metadato/ACL) de índice derivado y modelo. Criterio de aislamiento: preguntas de A sólo recuperan chunks autorizados A; B no recibe datos A aunque mismo nombre de documento. Además revalidación ACL tras revocación, parser aislado, logs sin prompt privado, salida y herramienta con autorización de servidor, no instrucciones del corpus. Un test modelo no prueba Qdrant, LLM ni vector store real. 

Método: matriz de corpus sintético con frases distintivas inocuas a/b y IDs ficticios; consulta autorizada positiva, cruzada negativa; documentar alcance y resultados esperados. Prueba egress en sandbox con salida bloqueada y evidencia de no envío, no contactar proveedores reales. Restauración de corpus y versión embeddings, reconstruir índice y validar search/ACL, no declarar equivalencia por count.

Caso agente: una acción propuesta se registra y requiere autoridad aparte; el modelo audit_gate no ejecuta herramientas. Revisar privilegios API y workflow n8n sin secretos. 

## Práctica y referencias

Ejercicio: proponer criterios y pruebas, marcar plataformas NOT_RUN. Referencias ASVS y M20, M28.

[Fuentes oficiales](referencia/fuentes.md).
