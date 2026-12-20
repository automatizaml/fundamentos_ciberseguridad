# 02. RSA-PSS: exponenciación modular, codificación EMSA y parámetros

**Objetivo:** interpretar una firma RSASSA-PSS con SHA-256, MGF1 y salt de 32 bytes, vincularla a la aritmética del módulo 09 y comprobar tanto verificación de biblioteca como inspección de codificación de firma propia. RFC 8017, §§8 y 9 (R170), FIPS 186-5 (R169).

## 1. La primitiva RSA no es el esquema

En RSA, el módulo n se forma mediante primos grandes; e es exponente público y d el privado, relacionados mediante inverso modular conforme al esquema. La primitiva de firma recibe un entero representativo de mensaje m' en [0,n-1] y calcula s = (m')^d mod n. La de verificación obtiene m' = s^e mod n. La capacidad de calcular ese valor público no convierte directamente en firma segura a la primitiva. Es la codificación EMSA-PSS, asociada al hash, sal, función de máscara y verificaciones de rango, la que define el esquema. No implementar RSA de bajo nivel para producción: faltan protecciones de tiempos, blinding, fault resistance, generación de claves y parámetros.

Firma con apéndice: el documento debe acompañar a la firma o recuperarse por medios externos. No se «descifra la firma para recuperar el documento»; se reconstruye o verifica una codificación de digest. La clave RSA de 2048 bits genera firma de 256 bytes. El digest SHA-256 tiene 32 bytes; no son el mismo tamaño ni medida de seguridad.

## 2. EMSA-PSS paso a paso

Sea M el mensaje; hLen=32 (SHA-256), sLen=32, emBits=modBits−1, emLen=ceil(emBits/8). Para RSA 2048, emBits=2047 y emLen=256. Se computa mHash=SHA256(M); se genera salt y se construye M'= ocho octetos cero || mHash || salt (72 octetos). H=Hash(M'). PS = bloque de ceros de emLen−sLen−hLen−2 = 190 bytes. DB = PS || 0x01 || salt, 223 bytes. dbMask = MGF1(H, emLen−hLen−1), también 223. maskedDB = DB XOR dbMask, y se fijan a cero los bits más altos que exceden emBits (uno en este caso). EM = maskedDB || H || 0xbc. Su longitud es 223+32+1=256.

```text
M -> mHash[32]
M' = 00*8 | mHash[32] | salt[32]
H = SHA256(M')
DB = PS[190] | 01 | salt[32]
dbMask = MGF1(H,223)
EM = maskedDB[223] | H[32] | bc
s = RSASP1(sk, OS2IP(EM)); firma = I2OSP(s,256)
```

OS2IP convierte cadena de bytes BIG endian en entero. I2OSP hace la operación inversa con longitud fijada, no una conversión de longitud variable. Ocho bytes iniciales son ceros, no el carácter ASCII '0'. El último byte 0xbc es trailer fijo del perfil. La máscara no pretende cifrar, sino vincular estructura y hash conforme a la prueba de seguridad y encoding. El salt es un valor aleatorio, no una segunda clave secreta. Firmar el mismo mensaje dos veces suele producir firmas diferentes; un comprobador no debe comparar firmas byte a byte para decidir equivalencia.

MGF1 genera longitud de salida deseada concatenando hash(seed||C), C de cuatro bytes big-endian desde cero. Para 223 bytes se calculan ceil(223/32)=7 bloques y se truncan a 223. Para 33 bytes hacen falta dos bloques, del segundo solo uno. MGF1 con SHA-256 y digest de mensaje SHA-256 son elecciones de este perfil. No necesariamente todos los perfiles PSS existentes usan esos mismos parámetros. Debe acordarse explícitamente el salt permitido; elegir en verificación cualquier salt puede tener implicaciones de interoperabilidad y política.

## 3. Verificación

Verificar longitud de firma k y rango del representante s, calcular RSAVP1 y convertir al ancho emLen, rechazar si trailer no coincide o bits sobrantes no son cero, extraer H y maskedDB, recuperar DB con MGF1 y máscara de bits, exigir PS de ceros y delimitador 01, recuperar salt, calcular H' de ocho ceros, mHash y salt, comparar H y H'. La biblioteca hace verificación de firma y maneja casos de forma robusta. El programa pss.py hace inspección didáctica de un perfil acotado después de generar firma mediante biblioteca; no crea firmas manuales ni se presenta como verificador seguro. En el escenario de una firma propia, leer EM mediante clave pública es una observación permitida; no revela privada, y el salt de PSS no es secreto de larga duración.

Al cambiar un solo byte de M, mHash cambia; el resultado H' esperado no coincide salvo una colisión preimagen impracticable bajo supuestos, se rechaza. Al alterar la firma, usualmente se rompe la estructura o comparación. Al usar pública ajena, no existe razón para que el representante satisfaga estructura/hashes de este mensaje. El programa retorna booleanos; en producción captura excepciones cuidadosamente sin divulgar material sensible ni permitir diferencias explotables.

## 4. Algoritmo, ASN.1 y compatibilidad

RSA-PSS tiene OID rsassaPss 1.2.840.113549.1.1.10; parámetros de algoritmo pueden especificar hash, MGF (por ejemplo MGF1 y su hash), longitud de salt y trailerField. El AlgorithmIdentifier debe interpretarse según estándar y política, no inferir por tamaño de firma. Una clave RSA puede estar asociada a firmas PSS o variantes por compatibilidad. RSA PKCS#1 v1.5 para firma usa otra codificación (DigestInfo ASN.1 y padding); no confundirlo con RSA-OAEP para cifrado ni con v1.5 de cifrado. No improvisar padding ni habilitar algoritmos débiles para leer documentos nuevos. Si se validan archivos antiguos, separar política histórica y generación actual. El módulo usa PSS en práctica cruda y ECDSA en CMS para evitar confusión de perfiles.

Almacenamiento: para 1000 documentos/día, dos firmas RSA-2048 por documento, 365 días, 730.000 firmas * 256 = 186.880.000 bytes (~178 MiB), solo firmas. No cuenta PDF, DER, certificados, timestamp, CRL, protección o backups. Si se codifica en base64, cada bloque de 3 bytes requiere 4 caracteres; la firma de 256 bytes ocupa 344 caracteres con padding. Estos números no determinan rendimiento de verificación ni requisitos legales.

## 5. Política profesional

Las privadas deben estar custodiadas con acceso mínimo y operación de firma restringida a contenido autorizado. Un HSM/KMS puede exigir parámetros PSS y controles de identidad; no es garantía de que la aplicación muestre y vincule el documento correcto. Una clave RSA de certificado de servicio no es automáticamente llave de firma documental. Registrar algoritmo y versión de política para permitir verificación futura. No reutilizar claves RSA de cifrado para firma salvo perfil explícito bien revisado, preferir roles separados.

**Práctica:** [B — PSS](laboratorios/B-pss.md), comparar estructura y validación de biblioteca, inspeccionar longitud de MGF1 33, rechazar firma truncada. Resuelve manualmente emLen/PS/DB para modulus 3072 con SHA-256/salt32: emLen 384, PS 318, DB 351. Vincula cada componente con el flujo de verificación; no calcules una privada ni pruebes claves de terceros.

Siguiente: [ECDSA](03-ecdsa.md).
