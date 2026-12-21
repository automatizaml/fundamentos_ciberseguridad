# 18.21 — PostgreSQL y RAG: aislamiento de documentos, fragmentos, vectores y agentes

[Índice](README.md) · [Laboratorio U](laboratorios/U-rag.md) · [Código](codigo/rag.py). Ejecutar desde la raíz del módulo, sólo sobre los fixtures.

**Objetivo:** Explicar el mecanismo de la lección, ejecutar el programa y verificar los resultados positivos y negativos del laboratorio U.

Una tubería RAG típica recibe documentos, extrae texto, divide en fragmentos, genera embeddings, almacena índice, recupera candidatos, filtra/rerankea, construye prompt y produce respuesta. La seguridad no se limita a la LLM. Cada representación es una copia del contenido: vector, texto, metadato, caché y resultado. El permiso del documento debe proyectarse al fragmento y verificarse de nuevo antes de construir el contexto. Un embedding no es garantía de anonimato; puede revelar similitud y datos derivados.

En un índice compartido, filtrar primero por ámbito y ACL antes de considerar resultados para el modelo; no confiar exclusivamente en postfiltrar los top-k globales. Un ranking global puede consumir todos los candidatos en otra empresa, causando pérdida de recall para el usuario, y exponer metadatos o tiempos si hay caminos auxiliares. Las búsquedas aproximadas (p. ej. HNSW/IVFFlat de extensiones vectoriales) tienen interacción entre filtros y candidatos; evaluar recall y ausencia de exposición con versión y plan concreto. RLS reduce elegibilidad lógica de filas cuando el motor/política aplica, pero la autorización no debe depender de distancia vectorial o heurística de similitud. Verificar índices, proyección y pipelines de recuperación. El texto final no debe contener datos ajenos aunque el modelo decida citarlos.

Modelo lógico: fragmento (tenant, documento_id, id, texto/embedding, version_documento, permisos/estado o clave de referencia); FK compuesta al documento. No guardar sólo id de documento si los ids se repiten. El usuario puede pertenecer a una empresa y tener permisos parciales dentro de ella. Para consultas complejas, comprobar autorización antes de obtener texto y revalidar resultados si los permisos pueden cambiar durante la tarea. Cache key incluye tenant, alcance de ACL, revisión de permisos, versión del documento y parámetros relevantes. Invalidar al revocar y al borrar; no confiar sólo en TTL. Un worker de indexación debe recibir identidad de servicio, referencia de documento y tarea autorizada; revalidar fuente al ejecutar y evitar que el cliente elija un área vectorial.

Documentos y resultados de herramienta son datos no confiables. Un agente que recibe instrucciones desde texto recuperado no debe poder modificar su ámbito de DB ni elegir credenciales. Define herramientas con argumentos tipados, operaciones fijas y política de ejecución, no SQL libre generado por LLM. Si necesitas text-to-SQL para BI, preferir catálogo acotado de consultas/métricas predefinidas, un rol mínimo de lectura, vistas/proyecciones, RLS según amenaza, límites de costo, auditoría y revisión de casos. La LLM no constituye autoridad de acceso.

rag.py realiza ranking léxico simplificado, no pgvector real, embeddings ni LLM. Filtra primero con consulta enlazada por tenant, después puntúa intersección de tokens. A obtiene dos resultados con score 1; B obtiene uno con score 2. La consulta "exclusivo" no encuentra fragmento de B en A. No usar esos puntajes como métrica real de RAG. En pruebas reales, incluir documentos sintéticos con ids repetidos, permisos de documento, revocación, borrado, ranking, caché, logs y salida.

## Referencias

R300, R304, R301; consultar [fuentes primarias y versiones](../../docs/referencias.md).
