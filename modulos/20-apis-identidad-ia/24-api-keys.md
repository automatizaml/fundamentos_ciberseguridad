# 20.24 — API keys: alta, hashing, rotación y revocación

[Índice](README.md) · [Laboratorio de mecanismo](laboratorios/L22-api_keys.md) · [Código](codigo/api_keys.py)

**Objetivo medible:** explicar la frontera y el mecanismo de esta lección, predecir el resultado permitido y denegado del laboratorio asociado, distinguir su garantía y sus límites, y documentar una condición de aceptación para tu arquitectura.

### Contrato de una llave

API key es credencial de aplicación o integración propia. No confundir identificador público con secreto, ni JWT con cualquier string. Genera raw de alta entropía (256 bits ejemplo), muestra una vez al emisor autorizado, guarda digest o esquema con identificador de búsqueda y digest; no contraseña humana. Vincula tenant, service principal, scopes, estado, emisión, exp, última actividad, dueño y versión. No utilizar email como key ni hash de datos predecibles. La key no debe entrar a frontend público, URLs, logs o soporte.

Emisión: comprobar que quien autoriza puede crear integración para ese tenant, scope acotado, límite de número de llaves y autorización fresca para privilegios altos. Una vez creada, permitir ver metadatos, no recuperar raw. Si extraviada, emitir nueva y retirar anterior. Rotación programada: crear sucesora, activar por cliente, observar uso, revocar anterior con plazo; en compromiso revocar inmediatamente y revisar alcance (diferente a rotación normal). La revocación debe verse en todas réplicas; aumentar TTL de cache retrasa efecto. Documentar acción sobre jobs pendientes y reintentos.

| Key A | Read A | Edit A | Read B | Después exp |
|---|---|---|---|---|
| Scope doc:read | Sí | No | No | No |

El código comprueba igualdad de digest local y permisos con reloj lógico. No realiza autenticación de quién emite la key, logging, concurrencia, TLS, nombre de header, rate limiter ni KMS. No se publica valor. En staging, verificar operación autenticada de alta, hash, permiso, cruce, expiración/revocación y rotación. No devolver digest en API pública: facilita exposición innecesaria y no es dato de negocio. Identificador de key para soporte puede ser un ID público generado, no fragmento secreto compartido.

### Diseño de uso

Para clientes de Firmatraza que integran ERP, una API key acotada a crear solicitudes de documento no debería firmar en nombre de usuario ni ver todas las empresas. Un conector Deepquery puede tener permisos de ingestión de una colección definida, sin acceder directamente a DB de embeddings de los otros clientes. Cada integración registra dueño, periodicidad, origen/red esperada como señal, límites de volumen y contacto para revocación. IP allowlist no sustituye autenticación y puede requerir gestión de NAT/proxies. Al recibir key, verifica recurso además del scope.

**Pregunta:** una key hash almacenada con high entropy puede usar SHA-256, al contrario de contraseña humana; protege raw, generación y transportes, no usar este criterio para contraseñas.

## Consolidación y referencias

Completa el caso dirigido del [laboratorio](laboratorios/L22-api_keys.md) y registra tus resultados. Para capítulos que comparten laboratorio, la práctica verifica el mecanismo parcial identificado en el texto, no los componentes de protocolo pendientes. Referencias primarias: R416, R383 en el [índice de fuentes](../../docs/referencias.md). Consulta: 21-12-2026.
