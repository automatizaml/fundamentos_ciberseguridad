# 26 · RAG: filtrado antes de recuperación, no censura posterior

La recuperación de referencia del aula es búsqueda lexical de intersección de palabras, no vector embeddings ni LLM. El endpoint toma purpose y query; deriva actor, consulta sólo documentos autorizados y vigentes del tenant antes de descifrar, puntúa localmente, devuelve IDs/versión/score de hasta cinco resultados. El límite de 100 candidatos es didáctico, no motor completo ni garantía de recall. El contenido no sale a modelo externo.

Para Deepquery-like, índice vectorial debe heredar ACL de documento, tenant, propósito, clasificación y versión. Filtrar dentro de consulta y verificar resultado antes de enviar fragmentos a modelo; un prompt «no reveles» no controla acceso. Nunca permitir que contenido recuperado otorgue permiso a herramienta. El modelo puede alucinar; validar citas, aplicar controles por herramienta y no ejecutar acciones sin autorización.

Pruebas: misma palabra en A y B, en HR privado y operations visible, y en documento restringido. El usuario A obtiene sólo su documento autorizado; manager B sólo B. RAG no recibe tokens, logs de credenciales ni secrets. Cambiar ACL debe invalidar cache/index; si el índice se restaura, reconciliar ledger y volver a probar propósito y rol.

Ampliación: diseñar dos colecciones por tenant o un índice compartido con filtro obligatorio; comparar costo, aislamiento, mantenimiento y backup. Implementar sólo con fixtures sintéticos en staging autorizado. [Guía](anexos/K-arquitecturas-negocio.md).
