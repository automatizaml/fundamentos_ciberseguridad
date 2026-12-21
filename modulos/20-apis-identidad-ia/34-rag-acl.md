# 20.34 — Permisos RAG: prefiltrado, chunks, citas y reranking

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L27-rag_acl.md) · [Código](codigo/rag_acl.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Filtro antes de ranking

Sea D corpus total, A(s,t,v) subconjunto de documentos permitidos al sujeto s, tenant t y versión v. Queremos top-k respecto de similitud sólo sobre A. Si recuperamos top-k de D y luego filtramos, podemos obtener menos de k o resultados pobres porque candidatos prohibidos ocupan puestos; además datos ajenos ya han cruzado fronteras internas. Si el filtro del motor es postfiltro por implementación, examina su semántica y riesgo: no enviar candidatos fuera del componente confinado y no exponer counts/scores ajenos. Si necesitas top-k autorizado completo, usa mecanismo que permita filtro previo o estructura separada. No confundir filtro ANN aproximado con búsqueda exacta.

Ejemplo puntuaciones A1 .81, A2 .79, B1 .95, k=2. u1 permitido sólo A1; ranking global B1 y A1 podría dar 1 candidato filtrado y revelar B1 internamente. Ranking de autorizados devuelve A1 sin B1. Si u1 no tiene otro doc, la respuesta no informa que B existe ni el total global. Para u3 acceso A2, resultado cambia legítimamente. La ACL se aplica por versión de documento y permisos del chunk, no sólo tenant. A un documento compartido se le aplican cambios de relación. Si una cita hace lookup doc_id, debe volver a autorizar, no confiar en id obtenido de búsqueda anterior. Si documento se borra o ACL cambia, título/preview/referencias no deben quedar en cache de otro usuario.

### Indexación y RLS

En PostgreSQL con FTS/pgvector, combinar contexto de tenant y RLS según diseño real, consultas parametrizadas y filtros compatibles con índices. Índices ANN y filtros pueden tener tradeoffs de recall/latencia; medir en dataset propio y versión concreta. Algunos motores vectoriales soportan filtro payload y colecciones/namespaces; no asumir RLS de Postgres protege Qdrant separado. No permitir cliente acceder a API vectorial con credencial global. Servicio retriever controla queries y proyecciones, DB/vector store con credencial restringida donde posible. La ingestión mantiene versión y provenance; si un documento tiene partes con distinta clasificación, segmenta ACL de chunk explícitamente.

Rag_acl.py recorre primero autorizados y luego scoring. La matriz tiene 3 sujetos x 2 tenants x 2 versiones=12 subcasos; u1 A1, u3 A2, u2 B1, lo demás vacío. No red, Qdrant, PG, embeddings o LLM. En prueba real, captura IDs permitidos en buffer controlado y comprueba que candidatos, reranking y citas coinciden; evita conservar texto confidencial. Dataset artificial con colisiones de ID y contenidos similares.

**Pregunta:** filtro tenant únicamente no controla documentos reservados dentro de A. ACL por relación y versión acompaña cada recuperación y cita.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L27-rag_acl.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R425, R426, R418 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
