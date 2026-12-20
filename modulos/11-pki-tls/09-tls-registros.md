# 09. TLS por dentro: capas, registros y flujos de bytes

TLS no es un algoritmo de cifrado sino un protocolo que coordina negociación, autenticación, derivación de claves, protección de registros y errores. HTTPS es HTTP sobre un canal TLS; TLS puede transportar otras aplicaciones. Estamos entre TCP y HTTP: un socket TCP entrega un flujo de octetos sin conservar límites de mensajes. TLS añade framing y protección. HTTP añade sus propios límites y semántica. QUIC integra el handshake TLS 1.3 en su transporte con protección distinta (módulo 06), sin usar la capa de registros TLS sobre TCP.

## Registros frente a mensajes

Un encabezado de registro TLS tiene cinco octetos: tipo de contenido (1), versión legacy (2, big-endian), longitud (2). El valor de longitud cuenta el fragmento posterior, no los cinco bytes. Ejemplo sintético:

```text
16 03 03 00 04  01 00 00 00
|  |____| |__|  |_________|
22  0303     4    fragmento
```

0x16 = 22 indica handshake y 0x0303 no prueba que el protocolo negociado sea TLS 1.2. TLS 1.3 usa legacy_record_version para compatibilidad; el ClientHello inicial puede usar 0x0301. En TLS 1.3 casi todo lo que sigue a ServerHello va protegido con ContentType exterior application_data (23/0x17), aunque dentro haya mensajes handshake, alertas o datos. Los valores conocidos incluyen 20 change_cipher_spec, 21 alert, 22 handshake, 23 application_data. Algunos registros ChangeCipherSpec de compatibilidad TLS 1.3 no representan activación criptográfica como en 1.2.

Un mensaje de handshake tiene su propio encabezado: tipo 1 byte, longitud 3 bytes, cuerpo. Tanto un mensaje puede fragmentarse en varios registros como un registro incluir varios mensajes; TCP puede fraccionar un registro en lecturas arbitrarias. Un parser robusto conserva buffer, comprueba límites antes de cortar y reensambla según capa. Un recv(4096) no garantiza un registro completo. No concatenar fragmentos protegidos como si fueran mensajes de handshake en claro. La longitud máxima de contenido TLSPlaintext es 2^14; la de TLSCiphertext 1.3 es 2^14+256 (RFC 8446). El parser genérico del curso acepta hasta 18432 para compatibilidad con ciertos límites históricos, no declara validación completa de TLS 1.3.

## Registro protegido TLS 1.3

Se construye TLSInnerPlaintext = contenido || tipo interno || ceros de padding opcional. Para cada dirección, época y clave hay número de secuencia implícito inicial cero; nonce = IV estático XOR representación del contador rellenada a la izquierda hasta longitud de IV. El contador no viaja como campo explícito en cada registro TLS 1.3. El encabezado exterior del registro TLSCiphertext (tipo 23, legacy version 0303, longitud) se autentica como AAD; el contenido interno se cifra y autentica con AEAD. El receptor deriva nonce con su contador y comprueba autenticación antes de entregar el plaintext. Rechaza alteración del header, ciphertext o tag al fallar autenticación. Los ceros de padding se retiran hasta hallar el tipo interno no cero; límites y formato también se verifican.

Ejemplo conceptual de contador: IV 12 bytes termina en aa bb cc; contador 1 representado en 12 bytes termina 00 00 01; nonce termina aa bb cd. Contador 2 termina aa bb ce. Dos sentidos usan secretos independientes, por eso ambos pueden comenzar en cero sin compartir nonce bajo misma clave. Al cambiar clave se inicia contador nuevo. No esperar que llegue a 2^64: existen límites de uso AEAD más estrictos y obligación de no reutilizar nonce; se requiere KeyUpdate o cierre según protocolo.

## Observabilidad y límites

Un observador sin secretos puede ver tamaño, dirección, timing y encabezado visible, y en handshake tradicional ClientHello y ServerHello. No puede deducir automáticamente tipo interno ni plaintext de registro protegido. El handshake autenticado tampoco es anonimato: DNS, IP, patrones de tráfico y SNI convencional exponen metadatos. ECH (cuando está soportado y correctamente configurado) protege un ClientHello interno frente a observadores; fuera de este laboratorio. TLS no impide a un endpoint autorizado leer los datos de su aplicación.

En el laboratorio se recolectan bytes desde ssl.MemoryBIO, exclusivamente de procesos propios. Se analiza el framing de la conexión sin instrumento de red, sin descifrar tráfico ni activar exportación de secretos. Se imprimen tipo y longitud, no clave ni payload. El parser reconoce registros completos y rechaza truncados y tipos no admitidos. No es IDS ni implementación TLS; no se usa para operar servidores. La biblioteca ssl realiza toda la criptografía.

[Laboratorio G](laboratorios/G-registros.md): comparar registros de flujo de cliente, servidor y datos de aplicación. [H](laboratorios/H-clienthello.md) examina el primer ClientHello propio antes de cifrar. En tus resultados, observa que el código exterior 23 aparece antes de enviar los datos HTTP. Explica por qué eso no es prueba de que se haya enviado una solicitud de negocio.

Siguiente: [handshake TLS 1.3](10-handshake-tls13.md).
