# 20.39 — MCP y conectores: identidad delegada, autorización y confianza

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L23-delegacion.md) · [Código](codigo/delegacion.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Cliente, servidor y tool resource

Model Context Protocol (MCP) permite que una aplicación cliente consuma herramientas, recursos y otros mecanismos de un servidor MCP. No es sinónimo de seguridad ni de aislamiento. Especificación de autorización se aplica a transportes HTTP soportados/versionados; transporte local/stdio tiene fronteras de proceso distintas. Verificar versión concreta del protocolo y SDK, metadata de recurso protegido y AS confiable, audience/resource binding, PKCE del flujo interactivo cuando aplica, manejo seguro de tokens y retos. No mandar token de cliente de un recurso a otro recurso sin autoridad adecuada. El servidor de herramientas no debe recibir secreto global del modelo ni tokens que no le correspondan.

### Inventario de conexiones

Cada servidor/conector debe tener dueño, versión/manifiesto, endpoint/transport permitido, autenticación, scopes, tenant, datos que puede leer/escribir, límite de resultados, egress, política de aprobación y revocación. Herramientas descubiertas dinámicamente son datos/configuración no confiable hasta evaluación: su descripción puede influir en comportamiento del modelo, no conceder permisos. Pinner versiones cuando sea posible y revisar cambios. No instalar servidores desconocidos en runtime con acceso a .env, home, Docker socket o archivos de clientes. En despliegue local, proceso separado mínima autoridad, mounts mínimos, no socket administrativo ni credencial universal, y política de red. Seguridad OS/Docker se profundiza 21–22.

### Flujo ilustrativo

Usuario u1 de A solicita búsqueda contractual. Host autentica y construye contexto; registry permite sólo servidor retriever conocido. Cliente MCP solicita acceso conforme a autorización del resource server; servidor verifica token, audiencia/recurso y permisos; tool recibe doc_id/dato de búsqueda y aplica ACL. Retorna fragmentos acotados autorizados; host los trata como datos inertes. El LLM no decide a qué host conectarse ni recibe tokens de herramientas directamente. Revisión independiente antes de acción externa. Delegacion.py demuestra recorte de authority (actor, tenant, scope y exp), no MCP, OAuth exchange real, red, cliente ni servidor. Especificación MCP consultada 2025-11-25; puede cambiar, no afirmar que es última; revisar implementation y metadata del entorno antes de adopción.

Amenazas diferenciales: confusión de issuer/audience, descubrimiento de servidor no confiable, retorno con instrucciones, acceso transversal por credenciales de servicio, registro de argumentos sensibles, herramientas demasiado amplias y pérdida de revocación. Controles: lista cerrada de integraciones, verify metadata/issuer, permisos mínimos por herramienta/tenant, scopes y grants, límites, escucha privada, aislamiento runtime, logs redaccionados y pruebas de no efecto.

**Pregunta:** ¿por qué no reenviar token de usuario del portal a un MCP arbitrario? Audiencia y autoridad no corresponden; se necesita flujo/credencial del recurso y política de delegación comprobada.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L23-delegacion.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R429, R430, R420 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
