# 20.47 — Caso Deepquery: ingestion, retrieval por usuario, chat y herramientas

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L27-rag_acl.md) · [Código](codigo/rag_acl.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Arquitectura estratégica

Portal multitenant, BFF, API con permiso chat/search/upload/ingest_admin/export, documentos privados, pipeline de parsing en cuarentena, índice separado o filtros comprobados y servicio LLM con contexto mínimo. Para cada tipo de usuario define relación (owner/HR/admin/lector/colaborador), campos permitidos, corpus, ACL de carpeta/documento, versión y ámbito de conversación. Una integración de empresa A no puede subir con tenant B; el pipeline hereda contexto desde registros confiables. Si documento incluye metadata "público", tratar como dato hasta aprobación de política.

Proceso de consulta: usuario autenticado → contexto tenant y roles → autorizar búsqueda → recuperar sólo chunks permitidos y metadatos mínimos → rerank permitido → constituir prompt con delimitación de fuente y límite → modelo genera respuesta/propuesta → citas revalidadas y salida conforme a clasificación → auditoría mínima. Si tool call requiere doc adicional, nueva decisión; si falta una fuente, responder sin acceso/insuficiente, no buscar global. Para un DP que responde nómina, no confundir acceso de un trabajador a su información con acceso a todos los sueldos. Las métricas de calidad RAG (recall, precisión, groundedness) se miden sobre corpus autorizado, nunca mejorarlas filtrando después de enviar datos ajenos.

### Protección de IA y herramientas

El agente no recibe API key de DB ni correo. Tool "buscar" utiliza servicio con audiencia y permiso restringidos, parámetros tipados, autoridad de usuario revalidada. Agente prepara resumen/documento, no ejecuta pago, firma, envío masivo o cambios sin flujo independiente. Presupuesto por run, actor y tenant, límite de contexto y costo; rechazos no amplían scope automáticamente. No exponer MCP arbitrario, URL libre, SQL genérico o terminal. Proteger datos de prompt/logs/caché y verificar políticas de residencia/retención del proveedor antes de enviar fuentes; no asumir que cifrado transporte equivale a privacidad contractual. Evaluar requisitos de sector y acuerdos de cliente.

### Retest integral

Fixture A/u1 permitido a1; u3 de A permite a2; B/u2 b1. Mismo texto "contrato" produce resultados distintos; cita no permite lookup B. Cambiar versión de permisos invalida cache. Documento ambiguo puede inducir propuesta fuera del catálogo; host la deniega. Aprobación de args antiguos falla; presupuesto no admite exceso. Reúne tests rag_acl, rag_cache, herramientas, aprobacion y API ASGI. No prueba Qdrant, pgvector, LLM, MCP o proveedor reales. Staging propio debe medir candidatos internos, contexto al modelo, citas, revocación, copia de cache, y no efecto de propuesta inválida.

**Pregunta:** ¿un filtro de salida de texto mitiga envío previo a LLM de documento B? No; la frontera de confidencialidad ocurre antes de generación.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L27-rag_acl.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R425, R426, R428, R430 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
