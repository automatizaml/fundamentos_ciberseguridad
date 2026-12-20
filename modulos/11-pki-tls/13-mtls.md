# 13. mTLS: autenticación de ambos extremos y autorización

En TLS con autenticación habitual, el cliente verifica al servidor. El servidor puede autenticar al usuario mediante credenciales a nivel de aplicación. En mutual TLS (mTLS) añade CertificateRequest, exige certificado del cliente y verifica ruta, propósito y posesión de clave. Esto no transforma cada certificado aceptado en administrador. Es un mecanismo de autenticación del canal y del principal que controla la clave; los privilegios son otra decisión.

## Intercambio y política

En TLS 1.3 la petición del servidor en el full handshake indica contexto (vacío en solicitud de handshake normal) y extensiones como algoritmos de firma aceptables y opcionalmente autoridades. El cliente selecciona certificado apropiado o devuelve una lista vacía si no dispone de uno; si el servidor exige certificado, debe rechazar ausencia. La cadena cliente se verifica con anclas propias del servidor (idealmente PKI y política delimitadas por función). CertificateVerify de cliente firma contexto distinto del servidor y transcript; Finished confirma secreto. La verificación genérica de servidor para nombre DNS no es la comprobación de identidad de cliente; define el identificador permitido por política, por ejemplo SAN URI específico.

El laboratorio usa una SAN URI spiffe://curso.test/tenant/A/service/api a modo de etiqueta sintética. No es un despliegue SPIFFE/SPIRE, ni prueba SVID, bundles, Workload API o identidad conforme a ese ecosistema. La biblioteca exige cert cliente y valida ruta. Después el código lee peer certificate DER, extrae SAN URI y aplica política propia de aceptación exacta. No usa CN, substring, encabezado o nombre en JSON entregado por el usuario como evidencia de identidad.

| Certificado | Ruta mTLS | Autorización tenant A/read | Decisión |
|---|---|---|---|
| A/service/api válido | Sí | Sí | Permitir |
| A/service/api válido | Sí | A/delete no permitido | Denegar |
| A/service/api válido | Sí | B/read no permitido | Denegar |
| B/service/api válido | Sí | Principal diferente | Denegar |
| Ausente | No | No se alcanza | Rechazar |
| De CA no confiable | No | No se alcanza | Rechazar |

Una CA puede firmar identidades para múltiples servicios y tenants, así que la autenticación establece una identidad, no una membresía arbitraria. El backend debe comprobar relación entre principal, tenant, recurso y operación en cada solicitud; obtener tenant del recurso y política confiable, no solo del path. En Postgres RLS, comprobar aislamiento incluso si un usuario autenticado intenta leer un ID ajeno. mTLS no elimina inyección SQL, errores en autorización, credenciales robadas, compromiso del workload o uso indebido de recursos.

## Terminación y fronteras

Si Nginx termina mTLS, la aplicación solo tiene un canal desde Nginx; no recibe directamente prueba criptográfica de la clave cliente externa. Transferir identidad en un encabezado solo es aceptable cuando el enlace proxy-backend y autenticación del proxy son de confianza, se elimina/sobrescribe cualquier encabezado aportado por el cliente y el backend es inaccesible directamente a clientes no autorizados. El backend debe tratar identidad como afirmación del proxy, no como certificado verificado por él. Alternativa: autenticar proxy y servicio mediante TLS/mTLS en red interna con su propia identidad/política; sigue siendo un segundo enlace. Documentar cuál frontera se protege, a quién se delega autenticación y qué ocurre si el proxy es comprometido.

Un protocolo externo como OAuth mTLS (RFC 8705, R161) puede vincular token a certificado. No es equivalente a usar mTLS genérico y luego emitir bearer tokens transferibles. Implementarlo requiere perfiles y validaciones de token/certificado, no es parte de esta demo.

## Operación

Inventario por servicio, dueño de identidad, CA, EKU, SAN, lugar de clave, fecha de rotación y política de baja. Procesos no privilegiados no deben leer claves de otros servicios. Usar identidad de workload individual en lugar de un único certificado compartido, y restringir emisión. Ante baja, revocar según política y retirar autorización del principal local de inmediato; no depender de que todo el mundo consulte la CRL. Comprueba expiración, renovación dual durante ventana compatible y comportamiento ante CA no disponible. En servicios replicados revisar cómo la reanudación TLS interacciona con política de autenticación y autorización.

[Laboratorio K](laboratorios/K-mtls.md): cuatro casos de autenticación/decisión local, más variantes en pruebas. La autenticación se hace con la biblioteca SSL; la autorización sintética no representa RLS ni un motor real. Anota en qué capa falla cada prueba. Comparar con el ejemplo de segmentación del módulo 08. En una arquitectura RAG, acceso a API de embeddings no debe implica permiso para consultar documentos de otra organización; en firma electrónica, acceso al servicio de correo no debe permitir emitir una firma por un usuario.

Siguiente: [SNI y ALPN](14-sni-alpn.md).
