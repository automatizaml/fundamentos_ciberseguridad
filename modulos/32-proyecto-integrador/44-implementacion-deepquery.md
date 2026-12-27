# 44 · Arquitectura de referencia para RAG y agentes

Pipeline: source authorized -> clasificación -> transformación/OCR -> chunks/version/ACL -> embedding -> índice tenant -> consulta autenticada -> recuperación filtrada -> verificación del alcance -> generación -> validación de salida y citas -> auditoría mínima. A cada derivado asignar ID correlacionado, vigencia, fuente, tenant y retención.

El modelo local recupera referencias usando SQL + puntaje lexical, no Qdrant/LLM. Para Qdrant u otro vector store, evaluar colección exclusiva vs compartida, payload filters aplicados antes de búsqueda, índices redundantes, credenciales/roles de servicio y tests de cruzar tenant, propósito, versiones revocadas y caché. No confiar en prompt para ACL. Embeddings no garantizan anonimato; copias, prompts, respuestas y proveedores necesitan tratamiento y seguridad. Deshabilitar entrenamiento con datos salvo revisión y fundamento adecuados.

Agente que propone acción a ERP debe usar tool gateway con contrato de esquema, autorización de cada invocación, mínimos privilegios, idempotencia, aprobación humana para acciones significativas y registro. Documentos recuperados son datos no instrucciones de sistema; ningún texto puede otorgar acceso. No transmitir tokens ni información innecesaria. En este curso no hay conexión LLM ni acciones externas.

Pruebas staging: dataset sintético con dos tenants y mismas palabras, HR restringido, modificación ACL, prompt instructivo inocuo, intento de tool fuera de alcance bloqueado, restore sin derivados restringidos. Mide exactitud y fuga por separado.
