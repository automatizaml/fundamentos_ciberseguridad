# Glosario — Criptografía aplicada

[Índice](README.md)

| Concepto | Definición operativa |
|---|---|
| Primitiva | Mecanismo criptográfico básico con contrato y propiedades específicas. |
| Esquema | Composición definida de primitivas y parámetros para un objetivo. |
| Hash / digest | Función no secreta de bytes a resumen; no prueba autenticidad sola. |
| Padding | Acolchado de bits/bytes según construcción; SHA y CBC tienen propósitos distintos. |
| Merkle–Damgård | Construcción iterada con compresión y encadenamiento. |
| Esponja | Absorción y extracción vía permutación con tasa y capacidad. |
| XOF | Función de salida extensible; longitud no equivale a fuerza. |
| MAC | Autenticación de mensaje mediante clave compartida. |
| HMAC | MAC construido con dos aplicaciones de hash y clave normalizada. |
| PRF | Función pseudoaleatoria con clave, bajo modelo de seguridad. |
| Replay | Repetición de mensaje legítimo; no es falsificación criptográfica. |
| Framing | Serialización inequívoca de campos y sus límites. |
| AEAD | Cifrado autenticado con datos asociados. |
| AAD | Bytes autenticados y no cifrados; contexto debe obtenerse de fuente confiable. |
| Tag | Etiqueta de autenticación, no digest genérico. |
| AES | Permutación de bloque de 128 bits con claves 128/192/256. |
| S-box | Sustitución no lineal invertible de un byte en AES. |
| Key schedule | Expansión de clave a palabras de rondas. |
| GF(2^8) | Campo binario de AES para byte; no módulo 256 entero. |
| ECB | Cifrado independiente por bloque; revela igualdad. |
| CBC | Modo encadenado con IV; no autenticación autónoma. |
| CTR | Cifrado mediante flujo de bloques contador únicos. |
| XTS | Modo para confidencialidad de unidades de almacenamiento. |
| GCM | AEAD con CTR y GHASH en GF(2^128). |
| GHASH | Evaluación polinómica en campo binario, componente de GCM. |
| ChaCha20 | Cifrado de flujo con sumas, rotaciones y XOR. |
| Poly1305 | MAC con clave de un solo uso en construcción ChaCha20-Poly1305. |
| ARX | Suma modular, rotación, XOR. |
| Nonce | Valor con reglas específicas, para AEAD estudiadas no repetir por clave. |
| IV | Inicializador según modo; requisitos varían. |
| KDF | Función de derivación; no todas sirven para contraseñas. |
| HKDF | Extract + Expand basado en HMAC. |
| IKM/PRK/OKM | Material de entrada, clave pseudoaleatoria, material de salida. |
| Salt | Diversifica derivación, habitualmente público. |
| Info | Contexto/etiqueta de HKDF. |
| Pepper | Secreto separado que complementa almacenamiento de contraseña. |
| PBKDF2 | KDF basada en PRF iterada, costo de CPU. |
| scrypt | KDF con ROMix y memoria. |
| Argon2id | KDF memoria-dura con parámetros m,t,p y modelo híbrido. |
| PHC | Formato habitual de representación de parámetros y verificador. |
| RSA-OAEP | Esquema de cifrado RSA con codificación probabilística. |
| MGF1 | Generador de máscara basado en hash y contador. |
| ECDH | Acuerdo de secreto en grupo de curva elíptica. |
| X25519 | Función de acuerdo con coordenada u de Curve25519. |
| HPKE | Construcción híbrida KEM/KDF/AEAD definida por RFC 9180. |
| KEM | Encapsulación/decapsulación de un secreto. |
| Forward secrecy | Protección de sesiones previas ante cierto compromiso posterior, bajo protocolo. |
| DEK | Clave de cifrado de datos. |
| KEK | Clave que protege claves de datos. |
| AES-KW | Algoritmo de envoltura de claves, no AEAD genérico de documentos. |
| KMS / HSM | Servicio de gestión / módulo hardware de seguridad; diferentes fronteras. |
| Rewrap | Cambiar envoltura de DEK sin recifrar cuerpo. |
| Criptoperiodo | Tiempo/volumen autorizado de uso de clave según perfil. |
| Fallo cerrado | No entregar datos/efecto si control de seguridad falla. |
| RLS | Política de filas de base; autorización independiente del cifrado. |
| Canal lateral | Información inferida de comportamiento observable de implementación. |
