# 10.9 — ChaCha20-Poly1305: palabras ARX, autenticador y AEAD

[Índice](README.md) · [Anterior](08-gcm.md) · [Siguiente](10-nonces.md)

**Objetivos:** interpretar cuarto de ronda y estado de ChaCha20, separar Poly1305 de AEAD, comparar perfiles con AES-GCM y reproducir vectores públicos. RFC 8439 (R135).

## 1. Estado y operación ARX

ChaCha20 es cifrador de flujo basado en sumas mod 2^32, rotaciones y XOR (ARX). El bloque ChaCha produce 64 bytes de flujo a partir de estado inicial de 16 palabras de 32 bits organizadas en matriz 4×4. Las palabras usan little endian; las primeras cuatro son constantes (representan ASCII "expand 32-byte k"), las siguientes ocho son clave de 256 bits, palabra 12 contador de 32 bits y 13–15 nonce de 96 bits para la variante IETF. No intercambiar nonce y contador con variantes históricas. El estado no se concatena como cadena hex arbitraria sin contrato.

Quarter-round actúa sobre cuatro registros (a,b,c,d):
```text
a += b; d ^= a; d <<< 16
c += d; b ^= c; b <<< 12
a += b; d ^= a; d <<< 8
c += d; b ^= c; b <<< 7
```
Cada += se reduce mod 2^32; las rotaciones son 32 bits. El acarreo de la suma modular introduce no linealidad respecto a XOR; las rotaciones propagan posiciones. Una double round aplica cuatro quarter-rounds a columnas (índices 0,4,8,12; 1,5,9,13; 2,6,10,14; 3,7,11,15) y cuatro diagonales (0,5,10,15; 1,6,11,12; 2,7,8,13; 3,4,9,14). Diez double rounds = veinte rondas. Se suma palabra a palabra estado inicial, se serializan palabras little endian y se produce bloque de flujo. Para cifrar, XOR con plaintext, incremento de contador por bloque. No pasar un mensaje por una sola quarter-round esperando ciphertext seguro. 

Vector público: entrada (11111111,01020304,9b8d6f43,01234567) → (ea2a92f4,cb1cf8ce,4581472e,5881c4bb). Verificar [chacha_traza.py](codigo/chacha_traza.py). No se implementan bloques de flujo de uso general en traza.

## 2. Poly1305: autenticación polinómica de una sola vez

Poly1305 toma clave de 32 bytes dividida en r (16) y s (16). Ambos se interpretan little endian. r se limita con máscara de clamping 0x0ffffffc0ffffffc0ffffffc0fffffff. p=2^130−5; acumulador inicial a=0. Por cada bloque de hasta 16 bytes, anexar 0x01 al final de sus bytes antes de interpretar como entero little endian; esto representa el bit adicional por longitud. Actualizar a=((a+n_i)·r) mod p. Finalmente sumar s y tomar resultado mod 2^128, serializar 16 bytes little endian. Esta es aritmética de enteros módulo primo, no GF(2^128) con XOR como GHASH. La clave de Poly1305 debe ser de un solo uso según el esquema que la genera; reutilizar r,s para mensajes distintos destruye condiciones de seguridad.

Para vector público RFC 8439 de mensaje `Cryptographic Forum Research Group`, clave de prueba 85d6be78…4149f51b, salida `a8061dc1305136c6c22b8baf0c0127a9`. El programa usa exactamente ese vector público fijo. No generar tag de mensajes externos ni reutilizar ese material para proteger datos. Diferencia importante: clamping no significa seleccionar cualquier r o realizar truncamiento libre del tag.

## 3. Ensamblaje AEAD IETF

Con clave de 256 bits y nonce público 96 bits, ChaCha20 con contador 0 produce bloque, primeros 32 bytes forman clave de un solo uso de Poly1305. El cifrado del plaintext empieza en contador 1. El autenticador recibe:
```text
AAD || pad16(AAD) || ciphertext || pad16(ciphertext)
     || uint64_le(len(AAD)) || uint64_le(len(ciphertext))
```
Aquí longitudes en **bytes** little endian, distinto a GCM (bits big endian). pad16 completa a múltiplo de 16 bytes, no añade bloque cuando ya está alineado. Tags de 16 bytes. Resultado de biblioteca C||T; datos asociados autentican sin cifrar. Nonce no se puede repetir con clave, pues se repite la clave de un solo uso Poly1305 y flujo. Contador de 32 bits limita bloques disponibles, 2^32−1 bloques de 64 bytes para plaintext bajo nonce; no interpretar este máximo como tolerable para cualquier contexto de uso. APIs pueden limitar mucho antes.

## 4. Comparación operacional

| Rasgo | AES-GCM | ChaCha20-Poly1305 |
|---|---|---|
| Mecanismo de cifrado | AES en CTR | Flujo ChaCha20 ARX |
| Clave en perfil | 32 bytes | 32 bytes |
| Nonce | 12 bytes | 12 bytes |
| Etiqueta | 16 bytes | 16 bytes |
| AAD | Sí | Sí |
| Autenticador | GHASH en campo binario y máscara AES | Poly1305 en primo y clave de un uso |
| Uso de longitud en autenticador | Bits BE | Bytes LE |
| Hardware | Puede aprovechar instrucciones AES/CLMUL | Buen rendimiento software, depende del equipo |

No hay velocidad universal. Benchmark en contexto real, CPU, backend, tamaño y volumen; las operaciones sensibles de aula deben usar biblioteca mantenida. No cambiar algoritmo según una cabecera arbitraria de cliente. Elegir un perfil y negociar/autenticar parámetros según protocolo. TLS 1.3 utiliza suites AEAD, no expondremos TLS en este módulo. Migrar perfiles exige compatibilidad, versión y claves separadas; nunca usar mismo material de clave y nonce en distintos algoritmos solo porque tamaño coincide.

**Práctica:** [10-G](laboratorios/10G-chacha.md), calcula primera suma y rotación del quarter-round; comprueba resultado completo y Poly1305. En [10-H](laboratorios/10H-aead.md) compara mensajes válidos y rechazo de AAD/ciphertext. R135, R137.
