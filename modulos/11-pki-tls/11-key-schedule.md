# 11. Key schedule de TLS 1.3: HKDF, transcript, claves y nonces

En el módulo 10 usamos combinaciones de primitivas. TLS no entrega el secreto ECDHE a AES directamente. Deriva jerarquías de secretos dependientes de contexto, del handshake y de la dirección. RFC 8446 §7.1 define HKDF-Extract y HKDF-Expand-Label; RFC 8448 (R158) publica trazas intermedias verificables. Este capítulo usa exclusivamente un vector público y no extrae secretos de conexiones.

## Funciones exactas

HKDF-Extract(salt, IKM) = HMAC-Hash(salt, IKM), con tratamiento especificado de ausencia de salt. HKDF-Expand(PRK, info, L) concatena T(1)..T(n), donde T(0) vacío, T(i)=HMAC(PRK,T(i-1)||info||octeto i), truncando a L bytes. Expand-Label construye una estructura HkdfLabel binaria:

- longitud de salida: uint16 big-endian;
- longitud de etiqueta: uint8; etiqueta ASCII = "tls13 " + Label;
- longitud de Context: uint8; luego Context;
- L debe respetar límites de HKDF y campos de protocolo.

Ejemplo con SHA-256 y etiqueta finished, contexto vacío, L=32: 00 20 | 0e | 74 6c 73 31 33 20 66 69 6e 69 73 68 65 64 | 00. No codificar el número 32 como ASCII ni omitir el prefijo. Derive-Secret(S,L,Messages) = HKDF-Expand-Label(S,L,Transcript-Hash(Messages),Hash.length). Hash de mensajes vacíos es hash de cero bytes, diferente de Context vacío para algunas expansiones.

## Tres fases del árbol de derivación

En handshake completo sin PSK, PSK ausente se representa por cero del tamaño del hash. La cadena simplificada:

```text
Early Secret = Extract(0, PSK o ceros)
  Derive-Secret(Early Secret, "derived", "")
Handshake Secret = Extract(derived, ECDHE)
  Derive-Secret(Handshake Secret, "c hs traffic", CH..SH)
  Derive-Secret(Handshake Secret, "s hs traffic", CH..SH)
  Derive-Secret(Handshake Secret, "derived", "")
Master Secret = Extract(derived, ceros)
  Derive-Secret(Master Secret, "c ap traffic", CH..ServerFinished)
  Derive-Secret(Master Secret, "s ap traffic", CH..ServerFinished)
  Derive-Secret(Master Secret, "exp master", CH..ServerFinished)
  Derive-Secret(Master Secret, "res master", CH..ClientFinished)
```

El texto vacío en Derive-Secret se hashea. La fase early también tiene etiquetas binder/early traffic en escenarios PSK (no calculadas en esta práctica). Cambiar un solo byte del transcript altera secretos de tráfico derivados de ese transcript. Los secretos c/s son diferentes aun usando el mismo secreto base; el prefijo y etiquetas separan dominios criptográficos. El servidor y el cliente obtienen por igual cada valor, pero uno usa c como escritura y otro como lectura. Tras ServerHello se pueden proteger mensajes con handshake keys; los application traffic secrets se derivan tras ServerFinished y los resumption secrets tras ClientFinished. No reutilizar handshake key para HTTP.

A partir del traffic secret T: key = HKDF-Expand-Label(T,"key","",key_length); iv = HKDF-Expand-Label(T,"iv","",iv_length); para Finished, finished_key = HKDF-Expand-Label(handshake_traffic_secret,"finished","",hash_length). La suite AES_128_GCM_SHA256 usa key de 16 bytes y SHA-256; AES_256_GCM_SHA384 usa key de 32 bytes y SHA-384. No confundir longitud del hash con tamaño de clave AEAD.

## Vector comprobado RFC 8448, sección 3

| Etapa | Primeros 8 octetos en hexadecimal |
|---|---|
| Early Secret | 33ad0a1c607ec03b |
| Early derived | 6f2615a108c702c5 |
| Handshake Secret | 1dc826e93606aa6f |
| client handshake traffic | b3eddb126e067f35 |
| server handshake traffic | b67b7d690cc16c4e |
| Master Secret | 18df06843d13a08b |
| Server finished_key | 008d3b66f816ea55 |

El vector aporta ECDHE shared secret y hash de transcript publicados. El programa calcula valores completos y compara, no se limita a imprimir constantes. Muestra prefijos para lectura y la suite comprueba todos los bytes. Es SHA-256 de referencia; el handshake local podría negociar SHA-384, por tanto no esperes coincidencia con los secretos ficticios. No hay captura, keylog ni claves de un servidor real. La derivación de valores intermedios en el vector demuestra que entendemos encoding y orden; no demuestra implementación TLS completa ni resistencia a canales laterales.

## Nonce y estado

Con IV de 12 octetos, se representa uint64 de secuencia en 12 bytes big-endian y se hace XOR. Si IV todo cero salvo último 0x10 y seq = 1, último nonce = 0x11. Distintas secuencias producen distintos nonces con mismo IV y ancho. Un contador fuera de [0,2^64-1] se rechaza. Los números de secuencia independientes no van en cada registro 1.3. El registro autenticado incluye header como AAD. Repetir clave/nonce de AEAD causa pérdida de seguridad (módulo 10). Los límites operativos de AEAD pueden requerir rotación mucho antes del límite matemático.

KeyUpdate deriva siguiente application traffic secret con etiqueta "traffic upd" y actualiza clave/IV; reinicia secuencia de esa dirección. No reemplaza certificado ni ECDHE original: no recupera seguridad ante compromiso del secreto actual sin un nuevo acuerdo cuando el atacante puede derivar sucesivos. Un nuevo handshake puede proporcionar nueva aportación efímera cuando se negocia ECDHE. El borrado de secretos en memoria y su gestión es responsabilidad de la biblioteca y runtime; Python no garantiza zeroization.

[Laboratorio I](laboratorios/I-hkdf.md): compara prefijos y resultados completos de pruebas, construye label y nonce, verifica separación de direcciones y errores de límites. El programa es educativo; no lo importes en una implementación de TLS.
Siguiente: [TLS 1.2 y reanudación](12-tls12-reanudacion.md).
