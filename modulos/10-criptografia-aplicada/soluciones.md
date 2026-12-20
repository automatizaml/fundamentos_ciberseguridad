# Soluciones y rúbrica del módulo 10

[Índice](README.md) · [Evaluación](evaluacion.md)

Los cálculos pueden justificarse con métodos equivalentes. No aceptar éxito de una función como evidencia de seguridad integral.

## A (30)

1. **8:** 61 62 63 80 + 52 ceros + longitud de 8 bytes 0000000000000018 (2). W0=61626380, W15=18 hex, W16=61626380, a0 actualizado=5d6aebcd (3). Feed-forward suma estado final de ronda al original módulo 2^32 y encadena; 56+1+8=65 bytes, padded a 128 (2). Prefijo secreto no MAC estándar y extensión Merkle–Damgård; HMAC (1).
2. **7:** tasa 1088 bits=136 bytes, capacidad 512 bits; absorb XOR y permutación, squeeze y dominio distinto (3). B=64,L=32; clave 80→SHA256 de 32→relleno 64, H((K0⊕opad)||H((K0⊕ipad)||M)) (2). Hash necesita referencia, MAC compartido, firma verificable públicamente con identidad y confianza (2).
3. **9:** polinomio x⁸+x⁴+x³+x+1, xtime(80)=1b (2); S-box 00→63 (1); 02·63=c6, 03·53=f5, XOR e0 y 8c=5f (2). w3 rotado 0d0e0f0c, SubWord d7ab76fe, Rcon1 XOR→d6ab76fe, XOR w0→d6aa74fd (2). Nr 10/12/14, última no MixColumns (2).
4. **6:** CBC C_i=E_K(P_i⊕C_{i−1}), IV inicial; P_i=D_K(C_i)⊕C_{i−1}. CTR C_i=P_i⊕E_K(counter_i) (2). Para 16, 16 bytes 0x10; para 17, 15 de 0x0f (2). Patrones no prueban integridad; AEAD combina propiedad C/AAD y rechaza tag inválido (2).

## B (30)

5. **10:** H=66e94bd4ef8a2c3b884cfa59ca342b2e; J0=00000000000000000000000000000001; X2=00000000000000000000000000000080; tag ab6e47d42cec13bdf53a67b21257bddf (4). Yi=(Yi−1⊕Xi)·H; identidad representación 1<<127 (2). ChaCha contador0 obtiene 32 bytes Poly1305, texto empieza 1; GCM longitudes bits BE; ChaCha bytes LE; nonce 12, tag16 (2). Repetición repite flujo y máscara/clave autenticador de un solo uso, pérdida de garantías (2).
6. **6:** λ=q(q−1)/(2·2^96)≈6,3108872354572e−12, P≈6,3108872354373e−12 (2). Snapshot repite contador/prefijo si clave sigue (1); coordinar rangos durables antes de uso o DEK independiente única por objeto, retries inmutables, nueva clave/epoch al restaurar (2). Límite por protocolo/volumen y presupuesto; ejemplo ficticio 10^8/1000=100000 s (1).
7. **6:** PRK=HMAC(salt,IKM); Ti=HMAC(PRK,Ti−1||info||uint8(i)), T0 vacío (2). 42 requiere 2 bloques, max8160 (1). Salt público, info contexto encuadrado/roles/tenant, claves distintas por etiqueta (2); no coste ajustable para contraseña (1).
8. **8:** 2 bloques×600000=1,2M PRF (2); scrypt 128*r*N=134217728 bytes=128 MiB (1); Argon2 64 MiB, presupuesto (1024−512)/64=8 verificaciones simultáneas idealizadas (2); migrar al verificar candidato, sal nueva, compare-and-swap, nunca rehash digest como P (2); lista de perfiles + límites antes de asignar memoria (1).

## C (25)

9. **7:** k=256,hLen=32, capacidad 190, PS=158 (2). DB=lHash||PS||01||M, seed aleatoria, dbMask=MGF1(seed,k−hLen−1), seedMask=MGF1(maskedDB,hLen), EM=00||maskedSeed||maskedDB (3). Usar DEK y AEAD para documento; cualquiera con pública puede generar sobre, no prueba emisor (2).
10. **6:** A=X25519(a,9), B=X25519(b,9), shared coincide, u de 32 bytes LE con reglas RFC (2); HKDF con contexto de roles/ambas públicas, abortar nulo (2). HPKE combina KEM/KDF/AEAD con protocolo, no es simple ECDH ni firma; forward secrecy depende claves efímeras borradas y contexto autenticado (2).
11. **12:** metadata de versión/kid/cuerpo+tag/nonce/DEK envuelta/tenant/doc/revisión y AAD reconstruido confiablemente (3); DEK cifra un objeto, KEK envuelve y protege alcance, AES-KW 40 bytes (2). Rewrap misma DEK sin alterar C/nonce, v1 solo lectura, actualización atómica (2). Compromiso de KEK puede afectar DEK envueltas copiadas; atender incidente, recifrado nuevo no restaura secreto pasado (2). Inventario completo copias antes retiro, autorización/RLS antes unwrap (2). 1000·(12+16+40)=68000 bytes sobre 100000 de plaintext, total 168000 binario sin metadata (1).

## D (15)

12. **7:** evidencia de programas y laboratorios (2), suite real 148 casos base (2), dos tests con resultados y explicación (2), límites explícitos (1). No penalizar distinta versión si se registra diferencia y se resuelven fallos de forma clara.
13. **8:** contención/revocación/inventario de alcance sin registrar claves (2); rotación con gestión de snapshots/recifrado si necesario (2); autenticación HMAC, verificación e idempotencia atómica, no duplicar efecto (2); evidencia de restauración, p95, InvalidTag agregados, pendientes y límites (2).

Umbrales orientativos, no acreditación: ≥85 comprensión sólida; 70–84 revisar errores específicos; <70 repetir cálculos/labs relevantes. Una solución que presenta un mecanismo de juguete como seguro pierde puntos de interpretación aunque coincida el vector.
