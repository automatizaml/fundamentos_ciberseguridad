# 42 · Deepquery: privacidad y RAG desde la ingesta a la respuesta

RAG incorpora documentos en un índice recuperable por similitud. El problema no termina en PDF original: fragmentos, metadatos, embeddings, prompts, caché, respuestas, bitácoras, exportaciones, backups y servicios de modelo constituyen cadena de tratamiento. Embeddings no son anónimos automáticamente.

```mermaid
flowchart LR
  A[Fuente autorizada] --> B[Clasificar y minimizar]
  B --> C[Índice con ACL y versión]
  D[Consulta y propósito] --> E[Recuperación filtrada]
  C --> E
  E --> F[Generación limitada]
  F --> G[Validación de evidencia y salida]
```

La ACL se aplica antes de entregar texto al modelo. Un prompt que pide no revelar nómina no sustituye seguridad. Combinar tenant, autorización documental, categoría, propósito y vigencia; los resultados deben contener sólo recursos autorizados. Invalidar caché al cambiar permisos. La generación puede combinar fragmentos; revisar fuga por consulta indirecta y salidas agregadas. En agentes, autorizar cada herramienta y acción, no ejecutar instrucciones encontradas en documentos como permisos.

Derechos y eliminación: mantener mapa de derivados ID documento-versión-fragmentos-vectores-caché; una corrección actualiza documentos y elimina versión accesible, salvo conservación legítima; probar que índice y restore no resucitan material. Si proveedor usa datos en entrenamiento, puede ser complejo eliminar; evitarlo cuando no se justifica y asegurar contrato y configuración.

[L33](laboratorios/L33-rag.md) filtra documentos ficticios antes de recuperación, no llama LLM ni nube. Test de tenant, finalidad, versión no vigente y rol. Revisar [módulo 20](../20-apis-identidad-ia/README.md). Fuentes [R927](referencia/fuentes.md#r927), [R929](referencia/fuentes.md#r929).
