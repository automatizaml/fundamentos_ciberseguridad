# Evaluación del módulo 10 — 100 puntos

[Índice](README.md) · [Soluciones](soluciones.md)

Tiempo orientativo 4–6 horas, no pilotado. Entrega razonamiento, cálculo, comandos y salidas mínimas sin material secreto. Usa casos sintéticos, no servicios reales. No basta responder con nombres de algoritmos; explica supuestos y controles complementarios.

## A. Primitivas y mecanismos — 30 puntos

1. **SHA-256 (8):** para abc, indica padding en bytes, W0, W15, W16, primera palabra de estado a después de la ronda 0; explica feed-forward, por qué 56 bytes producen dos bloques y por qué no se usa hash prefijado con secreto como HMAC.
2. **SHA-3 y MAC (7):** explica esponja (tasa/capacidad y delimitación), calcula bytes de tasa SHA3-256; presenta las dos etapas HMAC-SHA256, B,L, normalización de clave de 80 bytes. Contrasta hash, MAC y firma para un tercero.
3. **AES (9):** en vector de 10.6, explica m(x), calcula xtime(0x80), S-box de 0x00, primera salida de MixColumns para 63 53 e0 8c, w4 e identifica rondas de 128/192/256. ¿Qué operación falta en último round?
4. **Modos (6):** deriva ecuaciones CBC y CTR, calcula padding de 16 y 17 bytes, explica por qué comparar igualdad de bloques no demuestra integridad y por qué elegir AEAD.

## B. AEAD y derivación — 30 puntos

5. **GCM/ChaCha (10):** para vector GCM público de 10.8 indica H, J0, X2, tag, fórmula GHASH y convención de identidad. Contrasta cómo ChaCha20-Poly1305 deriva clave de un solo uso, orden/unidades de las longitudes y tamaño de nonce/tag. Explica dos fallos que provoca repetir nonce.
6. **Unicidad y riesgo (6):** calcula aproximación de colisión para 10^9 nonces uniformes de 96 bits bajo una clave; explica impacto de restauración de snapshot sobre contador. Diseña política para 4 workers y 1000 escrituras/s, justifica límite por clave y qué depende de protocolo. 
7. **HKDF (6):** diagrama Extract/Expand, calcula número de bloques para 42 bytes y máximo OKM; describe salt, info y etiquetas de roles/tenant. Explica por qué no sustituye Argon2id.
8. **Contraseñas (8):** explica PBKDF2 con c=600000 y salida 64 bytes usando SHA256, estima memoria scrypt N=2^17,r=8,p=1 y Argon2id 64 MiB, t3, p1 en VPS con 1 GiB y reserva 512 MiB. Diseña migración tras login válido y rechazo de metadata arbitraria.

## C. Asimetría y gestión — 25 puntos

9. **RSA-OAEP (7):** con RSA2048 SHA256, calcula mLen máximo y PS para DEK de 32 bytes; describe DB, seed, máscaras y EM; explica por qué no cifra documento directamente y por qué la pública no autentica emisor.
10. **X25519 (6):** describe acuerdo, 32 bytes LE, transcript, KDF, resultado nulo; distingue ECDH de HPKE y firma, y cuándo forward secrecy es una propiedad y no una promesa automática.
11. **Sobre multiempresa (12):** diseña esquema de metadata mínimo para dos tenants, define AAD confiable, responsabilidades DEK y KEK, tamaño AES-KW para DEK de 32 bytes, rotación/rewrap, actuación si KEK fue comprometida y criterio de retiro con snapshots. ¿Qué protege RLS que no protege cifrado? Indica sobrecarga binaria para 1000 documentos de tamaño 100 bytes cada uno y 40 bytes wrap por doc.

## D. Evidencia reproducible y diseño profesional — 15 puntos

12. **Suite (7):** ejecuta 16 programas, 16 laboratorios y suite de 148 casos; agrega dos tests a una copia local: uno de propiedad y otro de rechazo, explica qué cubren. Registra experiencia y cualquier diferencia/versiones. No imprimir material de claves ni registros de contraseña.
13. **Runbook (8):** redacta un procedimiento de tres secciones para incidente simulado de exposición de KEK y webhook repetido en portal ficticio. Incluye separación de permisos, verificación de impacto, estado de rotación, respuesta a replay, restauración y métricas (latencia, errores, pendientes), límites de pruebas. No despliegues ni ejecutes un ataque.

Los criterios de seguridad se evalúan además de cálculos. No se solicita diseñar cifrado propio, recuperar credenciales, realizar escaneo ni modificar ningún servicio.
