# 20.52 — Inventario de APIs, versionado, scopes y contratos de clientes

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L03-api_aula.md) · [Código](codigo/api_aula.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### La API desconocida no se protege por política escrita

Una aplicación evoluciona: rutas antiguas, versiones anteriores, endpoints de admin, jobs, webhooks, documentación y GraphQL/gRPC pueden coexistir. Inventario vincula método/ruta/protocolo, versión, propietario, clientes autorizados, perfil de auth, scopes/rol, acción, objetos, campos, límites y retest. No abrir rutas deprecated a petición por compatibilidad sin owner, fecha de retiro y pruebas. Una ruta sin consumidores no necesariamente puede eliminarse sin análisis, y una ruta sin documento no debe convertirse en excepción. Comparar OpenAPI de revisión exacta y política de gateway con implementación; OpenAPI describe contrato, no aplica autorización por sí solo. Si docs públicos revelan metadatos, política de exposición; seguridad no depende de esconder rutas.

| Ruta de aula | Método | Auth | Permiso |
|---|---|---|---|
| documentos/id | GET | JWT RS256 perfil API | doc:read + relación/tenant |
| documentos/id | PATCH | JWT RS256 perfil API | doc:edit + dueño/borrador |
| rag | GET | JWT RS256 perfil API | rag:read + filtro ACL |

En GraphQL, un endpoint transporta muchas operaciones; autorización por resolver, tipo/campo/objeto, profundidad/complexidad/batching y fragmentos, no sólo por URL. Proyección y dataloaders/cache necesitan contexto por sujeto/tenant. En gRPC, metadata/canal autenticado, métodos, streams, deadlines y mensajes acotados; no asumir llamada interna segura. No se ejecutan GraphQL/gRPC aquí; estas obligaciones proceden del mismo modelo de permisos y disponibilidad. Para WebSocket o streams, autorizar suscripción y cada efecto relevante, gestionar exp/revocación de sesiones prolongadas, validar origen cuando corresponde y límites; no confiar indefinidamente en autenticación de handshake.

### Gestión de cambios

Al añadir campo a salida, revisar BOPLA y datos de otros clientes; al añadir endpoint, evaluar taxonomía API, actor/finalidad, scope y matriz. Cambio de scope necesita migración de clientes y política de compatibilidad; no reutilizar el mismo string con autoridad más amplia sin versionado y consentimiento/política. Registrar cambios de dependencia (ASGI, PyJWT, IdP SDK) y reejecutar regresión. Contrato de rate limits/documentación para clientes legítimos evita fallos operacionales, no exponer detalles sensibles. En CI, comparar inventario registrado y rutas declaradas, requerir casos negativos antes de review. La suite ASGI no escanea ni descubre rutas externas.

**Pregunta:** un endpoint GraphQL único no significa una decisión por URL basta. El campo o resolver puede acceder a objetos y datos diferentes.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L03-api_aula.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R380, R381, R383 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
