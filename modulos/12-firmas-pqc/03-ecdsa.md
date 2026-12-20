# 03. ECDSA: puntos, orden de grupo, dos escalares y representación de firma

**Objetivo:** explicar las ecuaciones de firma y verificación, distinguir campo y orden, y transformar DER a forma fija sin modificar significado. Fuentes: FIPS 186-5 y NIST SP 800-186 (R169).

## 1. Contexto matemático

Con curvas Weierstrass sobre campo primo Fp, puntos satisfacen y²=x³+ax+b mod p y la suma de puntos crea un grupo. G es punto base, n su orden, d entero privado en [1,n-1], Q=dG pública. p define coordenadas del campo, n operaciones sobre escalares. Confundir p y n es un error común. P-256 (secp256r1) tiene tamaño de campo y orden cercano a 256 bits; no implica 256 bits de seguridad clásica. Las operaciones de suma y multiplicación escalar se delegan a biblioteca con validación de claves y medidas de canal lateral.

Sea e la representación del hash según longitud de orden (para P-256/SHA-256, 256 bits). Para firmar: obtener k único/adecuado al esquema en [1,n-1]; R=kG; r=x(R) mod n; si r=0 repetir según algoritmo. s=k^(-1)(e+rd) mod n; si s=0 repetir. Firma es el par (r,s). El verificador exige 1≤r,s≤n−1, calcula w=s^-1 mod n, u1=e w mod n, u2=r w mod n, P=u1G+u2Q; rechaza punto en infinito y compara x(P) mod n con r. Algebra: u1G+u2Q = (e+rd)s^-1 G = kG si todo es correcto. El hash no debe tratarse como entero sin aplicar el truncamiento especificado cuando hay más bits que n. No implementar esta operación fuera del aula.

La seguridad de la firma depende, además de la dificultad de logaritmo discreto, del manejo de k. Repetición, sesgo o exposición del nonce pueden comprometer la clave; no deben intentarse recuperar claves. Bibliotecas pueden usar ECDSA determinista (RFC 6979) o generación aleatoria aprobada según perfil. Determinismo no resuelve riesgo de canal lateral, fault attacks o una clave comprometida. No fijar k en producción, no registrar nonces ni escalares secretos. ECDSA no es ECDH: comparten familias de curvas, una firma y otra negociación de secretos. Las claves destinadas a funciones distintas tienen ciclo de vida y política separada.

## 2. Representación DER versus formato concatenado

En ASN.1 una firma ECDSA se codifica SEQUENCE de dos INTEGER positivos (r,s). INTEGER DER representa enteros con signo y codificación mínima; si el valor positivo tiene MSB=1, agrega 00 inicial para evitar interpretarlo negativo. Por ejemplo r=128, s=128 (valores puramente ilustrativos, no firma válida de un mensaje): DER 30 08 02 02 00 80 02 02 00 80. En raw P-256 se representan ambos en 32 bytes cada uno big-endian, con cero padding. DER de valores 1 y 1 sería 30 06 02 01 01 02 01 01, ocho bytes aunque la concatenación fija ocupa 64.

Para valores reales, DER suele medir 70–72 bytes; valores cortos pueden medir menos. No asumir 71 bytes siempre. JWS ES256, por ejemplo, requiere 64 bytes r||s para el algoritmo P-256/SHA-256 (RFC 7518), mientras una biblioteca de firma X.509 suele retornar DER. No escribir un parser propio que acepte longitudes negativas, redundancias o enteros fuera de rango; la biblioteca de serialización conoce la estructura. En nuestro conversor se comprueba orden n, longitud de 64, y se usa decode_dss_signature/encode_dss_signature. El conversor no acredita validez de firma: la ecuación de verificación sigue siendo necesaria.

```text
DER: 30 L [02 Lr INTEGER r] [02 Ls INTEGER s]
              |                    |
              v                    v
raw:  [ r:32 octetos ] || [ s:32 octetos ]
```

Matemáticamente (r,n−s) puede verificar la misma firma ECDSA. Algunos protocolos exigen «low-s» para representación canónica adicional. No toda implementación exige low-s y ECDSA no garantiza por sí sola una única representación válida. Si usas hash de firma para detectar duplicado, dos representaciones válidas del mismo acto no son necesariamente misma secuencia de bytes. Identificador de transacción debe derivarse de contexto (principal, documento, revisión, operación e idempotencia), no solo firma. No normalices una firma una vez incluida en un PDF/manifestación protegida; cambiar bytes afecta evidencia y otros sellos.

## 3. Certificados y verificaciones

Un certificado ECDSA contiene clave pública en SPKI con parámetros de curva; su firma de CA puede haber usado otro algoritmo. El algoritmo del certificado y de firma de datos son dos elecciones; verificador debe validar cadena, KU (digitalSignature, contentCommitment según perfil) y EKU/política adecuados. Etiquetar curva equivocada como P-256 o usar key import sin verificar tipo rompe política. Firma cruda no lleva nombre de algoritmo; metadatos en formato y política son esenciales.

En un servicio multi-actor, robustez de verificación significa verificar la pública que se espera, no aquella que el solicitante proporciona como «mía» sin anclaje. Validar previo enrolamiento/identidad y credencial. En cliente local, compara huella del certificado auténtico. En un servicio de firma remoto, revisar si usuario realmente controla operación, si autorización requiere factor y cuánto dura. La implementación no debe aceptar un hash arbitrario sin vincular propósito.

**Práctica:** [C](laboratorios/C-ecdsa.md). Comprueba DER → raw → DER de firma propia y verificación; genera valores r,s ilustrativos de formato para comprobar 00 inicial, y rechaza cero o n. Razona por qué raw 64 no demuestra que los escalares satisfagan ecuación. No se hacen ejercicios de recuperación de privadas.

Siguiente: [EdDSA](04-eddsa.md).
