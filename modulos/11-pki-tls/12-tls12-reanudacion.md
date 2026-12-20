# 12. TLS 1.2, reanudación, PSK y riesgo de 0-RTT

TLS 1.3 simplifica negociación y elimina diseños legados de TLS 1.2; comprender ambos ayuda a administrar clientes heterogéneos sin convertir compatibilidad en una degradación inadvertida. Como baseline, RFC 9325 (R162) recomienda soportar TLS 1.3, y cuando procede TLS 1.2 con configuración segura; TLS 1.0/1.1 están deprecados (RFC 8996). No habilitarlos para «arreglar» un equipo antiguo sin estrategia de reemplazo. El laboratorio restringe cada contexto a 1.3 o, en una comparación deliberada, 1.2.

## Diferencia de suites y tiempos

En TLS 1.2 el nombre ECDHE-ECDSA-AES256-GCM-SHA384 describe acuerdo efímero ECDHE, autenticación de servidor por ECDSA, AEAD AES-GCM y hash de PRF. En TLS 1.3 la suite TLS_AES_256_GCM_SHA384 no especifica grupo ni firma. En 1.2 hay mensajes ServerKeyExchange (para ECDHE, firmado sobre parámetros conforme al protocolo), ClientKeyExchange y ChangeCipherSpec en un flujo completo típico; CertificateVerify cuando exige autenticación cliente. El certificado del servidor se transmite antes de cifrar handshake. Finished verifica claves y transcript empleando el PRF especificado. En 1.3, ServerHello habilita handshake encryption y Certificate/CertificateVerify se transmiten protegidos.

En 1.2, premaster_secret obtenido por ECDHE alimenta PRF. Esquema histórico: master_secret de 48 bytes = PRF(premaster_secret,"master secret",ClientRandom||ServerRandom)[0..47]; key_block = PRF(master_secret,"key expansion",ServerRandom||ClientRandom), dividido según suite en MAC/enc keys e IV cuando corresponda. Extended Master Secret (RFC 7627) vincula master a session_hash del transcript, con etiqueta "extended master secret"; evita ciertas debilidades del enlace de sesión original. No confundir con jerarquía HKDF de 1.3. El valor y longitud de clave/IV dependen de suite. No implementamos PRF legado ni registramos tráfico fuera de laboratorio.

Intercambio RSA estático histórico cifraba premaster con la clave pública RSA del certificado; si se comprometía posteriormente la privada, podían verse afectadas sesiones antiguas capturadas. ECDHE aporta secreto de sesión efímero; la propiedad forward secrecy depende de generación/borrado correctos y que no se comprometan secretos efímeros o del endpoint. RSA como algoritmo de firma en autenticación moderna no equivale a intercambio RSA estático. Nunca habilitar suites obsoletas para demostrar esta diferencia.

## Latencia y resumption

Full handshake convencional TLS 1.3 permite establecer claves de aplicación tras una ida y vuelta de mensajes (sin contar TCP, DNS, HRR, red); TLS 1.2 full handshake suele requerir más intercambios. El tiempo real depende de red, pérdida de paquetes, verificación, tamaño de certificado y carga. No extrapolar benchmarks de MemoryBIO a VPS productivo.

TLS 1.3 NewSessionTicket después de handshake permite reanudar con PSK derivada de resumption master secret y nonce del ticket. El cliente conserva identidad de ticket y datos de sesión; el servidor puede mantener estado o proteger ticket con claves gestionadas. En ClientHello nuevo se incluyen identities y binders que autentican conocimiento de PSK y se vinculan a un transcript parcial conforme a RFC. El servidor selecciona una identidad y modo PSK. PSK-DHE combina nueva contribución efímera; PSK-only no ofrece forward secrecy frente a posterior compromiso de la PSK de esa sesión. Caducidad, rotación de clave de ticket, revocación/autorización y afinidad entre réplicas son cuestiones de diseño. La CA y el certificado del full handshake no sustituyen toda decisión de autorización de cada conexión reanudada.

## Early data / 0-RTT

0-RTT permite enviar datos antes de concluir nuevo handshake usando secreto derivado de PSK. El servidor puede rechazarlos incluso y continuar conexión. Son susceptibles de replay: un sistema distribuido con varios nodos no puede asumir unicidad por el simple hecho de que AEAD autentique bytes. Tampoco proporcionan forward secrecy frente a compromiso posterior de PSK en el sentido del handshake completo con nueva aportación DHE.

Ejemplo SaaS: POST /firmar o POST /pagar jamás deben aceptarse como early data sin una arquitectura especializada que contemple replay; ni una operación GET es necesariamente segura si tiene efecto lateral. Una lectura también puede involucrar datos sensibles, cuotas o tokens. Preferir deshabilitar early data en operaciones sensibles y definir explícitamente semántica de reintento e idempotencia, con validaciones de autorización y estado. Una clave de idempotencia no arregla automáticamente replay entre nodos o tenants: debe acotarse al principal y operación y ser procesada atomicamente.

| Capacidad | TLS 1.2 (seguro) | TLS 1.3 |
|---|---|---|
| Acuerdo con forward secrecy | ECDHE | DHE/ECDHE en full handshake |
| Autenticación del servidor | Certificado y firma del intercambio/Finished | CertificateVerify y Finished |
| Derivación | PRF y EMS según soporte | HKDF por etapas |
| Cifrado de certificado del servidor | No en flujo típico | Sí tras ServerHello |
| Reanudación | IDs/tickets según aplicación | PSK/tickets |
| Early data estándar TLS 1.3 | No | Opcional, replay posible |

[Laboratorio J](laboratorios/J-tls.md) muestra versión y suite reales en contextos disjuntos, verifica fallo de incompatibilidad. No fuerza legado inseguro, no mide latencia real, no simula reanudación ni 0-RTT: son análisis de protocolo, y la biblioteca/testing de clientes de producción deberá verificarlos independientemente.

Siguiente: [mTLS](13-mtls.md).
