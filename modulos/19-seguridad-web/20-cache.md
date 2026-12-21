# 19.20 — Caches, revocación, CDN, URL y separación de autoridad

[Índice](README.md) · [Laboratorio 20](laboratorios/L20-cache.md) · [Código](codigo/cache.py).

**Objetivo:** Explicar el mecanismo, identificar la frontera de confianza, distinguir evidencia y límites, y completar el oráculo de la práctica o el diseño de aceptación propuesto.

Las caches son copias con su propia frontera. Un resultado se calcula dentro de una transacción con ACL/RLS, pero puede almacenarse o servirse después sin la misma decisión. Una clave que sólo usa doc_id puede mezclar dos empresas con id 1. Una clave por tenant todavía es insuficiente si usuarios del mismo tenant tienen permisos diferentes. El contenido también puede cambiar tras revocación, modificación de documento o migración de permisos. El cache debe derivar sus dimensiones de autoridad, no de un string elegido por cliente.

Cache de DTO requiere tenant, sujeto o alcance de ACL, versión/revisión de permisos, recurso, representación/parametrización y versión de contenido según contrato. No incluir token bruto en clave o logs. Reautorizar antes de devolver valor, invalidar ante revocación y cambios de ACL, calibrar TTL y considerar consistencia de invalidación en múltiples procesos. La autorización de un objeto válido ayer puede no autorizar hoy. Cache de sesión, preflight CORS, respuesta HTTP, fragments RAG, CDN, proxy y navegador no tienen la misma semántica. No confiar en Vary como política de acceso: Vary describe dimensiones de cache, no prueba identidad. Para respuestas privadas de firma/documentos, usar private/no-store según diseño y comprobar que proxy/CDN no contradice cabeceras; no-store es directiva de cache, no barrera contra copia por cliente legítimo. Relacionar ETag/If-None-Match y 304 con autorización: aun si una representación no cambió, no se debe confirmar a sujeto que ya no tiene acceso ni filtrar metadatos.

cache.py guarda DTO por (sujeto,tenant,id,revision) en memoria; llama obtener antes de cualquier lectura, no usa el valor cacheado para autorizar. Devuelve copia de dict para evitar mutación por llamador, invalida por sujeto. El fixture no cambia permisos ni títulos durante ejecución, por lo que prueba aislamiento de claves y reautorización declarativa, no invalidación distribuida real. revision es de fixture y debe derivarse en un sistema real de una fuente de control de versión confiable. Demuestra A y B con id repetido, intento de A sobre B denegado e invalidación deja sólo B. La app ASGI trabaja sin cache de datos, conserva no-store en respuestas de JSON y descargas de prueba.

Para Deepquery, almacenar respuesta de agente puede incluir texto recuperado de múltiples documentos; la clave necesita contexto de ACL y versión de permisos y fuentes, y devolución debe revalidar elegibilidad de las fuentes. A veces conviene no cachear respuestas privadas. Para BI, resultados agregados pueden corresponder al ámbito y período, no compartir entre usuarios si permisos difieren. Para soporte, un acceso excepcional debe tener caducidad y no dejar cache persistente a usuario de otro tenant.

**Práctica:** crea esquema de clave para resumen documental, identifica quién asigna revisión y qué se invalida al cambiar ACL. Verifica copias inmutables y caso de id repetido. No medir privacidad a partir de tasa alta de cache hit.

## Referencias

R357, R363, R364; consultar [fuentes primarias](../../docs/referencias.md).
