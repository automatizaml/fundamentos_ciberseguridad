# 10. Handshake TLS 1.3: negociación, autenticación y transcript

La pregunta central es cómo cliente y servidor acuerdan claves sin transmitirlas y además vinculan el acuerdo al servidor correcto. TLS 1.3 (RFC 8446, R157) separa la suite AEAD/hash de algoritmo de firma, grupo de intercambio, identidad y protocolo de aplicación. Una suite TLS_AES_128_GCM_SHA256 indica AEAD AES-GCM de 128 bits y SHA-256 para HKDF/transcript: no dice RSA, ECDSA, X25519 ni si hay autenticación mutua.

## ClientHello y ServerHello

ClientHello incluye legacy_version 0303, random de 32 bytes, legacy_session_id, lista de cipher_suites, métodos de compresión legacy (null) y extensiones. supported_versions permite indicar TLS 1.3 (0304). supported_groups anuncia grupos; key_share transporta claves públicas efímeras para grupos específicos; signature_algorithms anuncia firmas aceptables para autenticación; server_name SNI, ALPN protocolos de aplicación, y opcionalmente PSK/binder. El servidor selecciona alternativas compatibles, no las preferencias a ciegas. Si no hay un grupo común aceptable no se negocia; si grupo común sin key_share apropiado puede ocurrir HelloRetryRequest, con reglas estrictas.

ServerHello contiene versión seleccionada, suite y key share del servidor. Ambos calculan el mismo secreto ECDHE con privada local efímera y pública remota. Ejemplo conceptual X25519: cliente elige a y publica A, servidor elige b y publica B; shared = X25519(a,B) = X25519(b,A). Las privadas no viajan. Sin autenticación, un tercero podría establecer dos acuerdos separados; TLS vincula transcript y certificados a la prueba de posesión de clave mediante CertificateVerify y Finished. El random no es por sí solo secreto. La clave de certificado tampoco se usa aquí para cifrar directamente los bytes de HTTP.

```mermaid
sequenceDiagram
 participant C as Cliente
 participant S as Servidor
 C->>S: ClientHello (versiones, key_share, SNI, ALPN)
 S->>C: ServerHello (grupo, suite, key_share)
 Note over C,S: Derivan handshake traffic secrets
 S->>C: {EncryptedExtensions}
 S->>C: {CertificateRequest opcional}
 S->>C: {Certificate}
 S->>C: {CertificateVerify}
 S->>C: {Finished}
 Note over C,S: Cliente valida identidad, firma y Finished
 C->>S: {Certificate, CertificateVerify si se pide}
 C->>S: {Finished}
 Note over C,S: Secretos de aplicación separados
 C->>S: [Application Data AEAD]
 S-->>C: [Application Data AEAD]
```

Llaves/diagramas indican datos protegidos; son simplificación de full handshake sin PSK, HRR ni 0-RTT. El servidor puede enviar datos de aplicación después de su Finished bajo clave de aplicación según estado del protocolo, aunque todavía debe completar autenticación cliente si es requerida. No se toman decisiones de acceso sensibles antes de tener autenticación y autorización adecuadas.

## Qué autentica cada elemento

EncryptedExtensions contiene respuestas de extensiones no incluidas en ServerHello, como ALPN. Certificate lleva la cadena. El cliente construye/verifica ruta, tiempo, identidad y uso. CertificateVerify demuestra posesión de la clave privada de certificado y vincula la firma al handshake. El contenido a firmar es: 64 octetos 0x20, el string de contexto "TLS 1.3, server CertificateVerify" (o "TLS 1.3, client CertificateVerify"), un 0x00 separador y hash del transcript hasta antes de CertificateVerify. El contexto distinto por sentido y protocolo limita reutilización de firmas en otros usos. El algoritmo de firma se negocia conforme a capacidades y tipo de certificado; la suite no lo fija.

Finished contiene verify_data = HMAC(finished_key, Transcript-Hash(mensajes previos)). finished_key se deriva del handshake traffic secret correspondiente con etiqueta "finished". No es simplemente hash público de paquetes: confirma conocimiento de secreto derivado y autenticidad del transcript. Una firma de CA prueba emisión del certificado, CertificateVerify prueba que el endpoint de esta conexión posee la clave privada y Finished confirma acuerdo y secuencia autenticados. Los tres cumplen funciones diferentes.

El transcript es concatenación de mensajes de handshake codificados (tipo, longitud de tres bytes y cuerpo exacto), no incluyendo cabeceras de registro ni de TCP. Transcript-Hash usa hash de la suite, no necesariamente hash de firma CA. La llegada en varios segmentos no altera el transcript. HelloRetryRequest tiene tratamiento especial: reemplaza el primer ClientHello por mensaje sintético message_hash (tipo 254, longitud del hash en tres bytes, Hash(ClientHello1)) y sigue HRR y ClientHello2. Esto conserva vinculación criptográfica sin almacenar todo el primer mensaje en cada caso. La biblioteca implementa este detalle; no lo recreamos sobre conexiones reales.

## Alertas y decisiones

Si el cliente recibe certificado para nombre equivocado: puede haber éxito TCP, negociación de versión, acuerdo de claves y descifrado de registros handshake, pero debe abortar antes de confiar en la aplicación. Si no confía en R o falta intermedia, se rechaza la ruta. Si una aplicación no usa hostname verification, la validación de CA por sí sola es insuficiente. Un fallo de ALPN o versión es distinto del fallo de certificado. Si las firmas no son compatibles, el problema está en negociación y credenciales, no DNS.

Casos negativos del laboratorio J: CA alternativa, intermedia omitida, certificado caducado, hostname incorrecto, incompatibilidad de versiones, ausencia de certificado cliente. No se reduce TLS mínimo ni se relaja verificación al fallar. TLS 1.2 se practica como contraste explícito en laboratorio local. El código MemoryBIO alimenta ida y vuelta los buffers de dos contextos SSL hasta handshake completo, con límite para evitar bucle. No existe socket externo. El parser H puede leer extensiones del ClientHello inicial; orden, GREASE y tamaños dependen de implementación. Evita interpretar una impresión local como obligación universal.

## Evidencia profesional

Verifica versión y cipher efectiva, ALPN seleccionado, cadena, nombre, hora, y una prueba negativa. No basta ver el candado. Si el handshake es correcto y se devuelve HTTP 403, eso puede indicar un control de autorización correcto. Conserva metadatos relevantes y código de error, nunca claves privadas ni secretos de tráfico. Explica en una revisión qué asegura cada nivel y qué no.

[Laboratorio H](laboratorios/H-clienthello.md), [J](laboratorios/J-tls.md) y [O](laboratorios/O-https.md).
Siguiente: [key schedule](11-key-schedule.md).
