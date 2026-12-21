# 20.33 — Arquitectura RAG segura: corpus, índice, búsqueda y generación

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L27-rag_acl.md) · [Código](codigo/rag_acl.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Separar contenido de autoridad

Un RAG (retrieval augmented generation) recupera información que facilita a un modelo responder. Flujo habitual: alta de documentos, parsing, chunks, embeddings, índice vectorial/metadatos, búsqueda, reranking, contexto del modelo, generación, citas y respuesta. Cada etapa cambia representación de datos y puede cruzar fronteiras de confianza. Embedding es representación derivada, no anonimización garantizada ni autorización. Índice compartido no debe permitir consultas sin permisos. Un documento que contiene una instrucción sigue siendo dato y no cambia el sistema o permiso de herramientas. El modelo no es un adjudicador confiable de identidad.

```mermaid
flowchart LR
 A[Documento propio y ACL] --> P[Parser aislado]
 P --> C[Chunks con tenant, id y versión]
 C --> V[Índice privado]
 U[Consulta con sujeto autenticado] --> G[PEP y filtro de autoridad]
 G --> V
 V --> R[Reranking sólo permitido]
 R --> M[Contexto acotado al LLM]
 M --> O[Validación y citas]
 O --> E[Respuesta auditada]
```

Ingestión: autenticar quien carga, identificar tenant y ACL desde negocio, validar formato/tamaño/cuarentena (módulo 19), conservar id/hash/versión de fuente y derivado, no confiar en metadata del documento para propietario. Cada chunk hereda tenant, doc, versión, clasificación y relación de acceso; si cambio ACL, invalidar embeddings/metadata/quota/cache según motor y plazo. No usar colección llamada con texto del usuario como única frontera. Colecciones por tenant pueden ayudar segmentación; si comparten índice, filtro server-side obligatorio en búsqueda y recuperaciones secundarias.

### Caso de Deepquery

Empresa A tiene contrato capacitación y reservado; u1 puede ver primero, u3 reservado. B tiene contrato nómina. Consulta "contrato" coincide semánticamente con los tres. Autoriza primero, rankea sólo elegibles, devuelve citas sólo permitidas, revalida al servir detalle. No buscar global y confiar en instrucciones "no mostrar B"; si LLM recibe B, ya cruzó límite. El programa usa texto simple y scoring por intersección de palabras, no embeddings, vector engine ni LLM. Devuelve a1 para u1 A y b1 para u2 B; u1 B vacío. Es un modelo verificable de ACL previo al ranking. No prueba leakage por score/frecuencia, metadatos, chunks vecinos o motor real.

### Evaluación pedagógica

Dibuja flujo de una búsqueda, identifica al menos 7 representaciones y quién autoriza cada una. Para cada campo guarda propósito mínimo: doc_id para cita, tenant para filtro, versión para revocación, ACL para relación, clasificación para egreso; no copiar permisos en el prompt. Prueba corpus sintético con documentos similares de dos tenants y mismo doc_id lógico, y verifica tanto resultados como candidatos que recibe modelo. En infraestructura propia revisa consultas internas y cache, no sólo texto final.

**Pregunta:** un modelo que responde "no puedo revelar B" después de haber recibido fragmento B ya falló aislamiento. El control se ubica antes del contexto.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L27-rag_acl.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R424, R425, R426 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
