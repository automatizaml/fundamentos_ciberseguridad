# 10.13 — RSA real, OAEP e hibridación con cifrado simétrico

[Índice](README.md) · [Anterior](12-password-kdf.md) · [Siguiente](14-x25519.md)

**Objetivos:** distinguir operación RSA de esquema seguro, describir OAEP y capacidad, seguir un cifrado híbrido autenticado, reconocer errores y evolución. R126 (RFC 8017), R124.

## 1. La operación matemática que no debemos usar directamente

Módulo 09 explicó n=pq, e y d tales que relación de exponentes permite m→m^e mod n→m. En RSA real, claves se generan por biblioteca, n de cientos de bytes, e común 65537, d privado y parámetros CRT privados para optimizar. La operación RSA requiere representantes enteros en [0,n−1] y procedimientos I2OSP (entero a string de octetos de tamaño fijo), OS2IP (inverso). Raw RSA es determinista y posee estructura algebraica; no es esquema seguro de cifrado de mensajes. No implementar generación, comprobación de primos/validación privada, blinding ni CRT manual en un sistema real.

RSAES-OAEP es una codificación probabilística que transforma un mensaje de longitud limitada a un bloque apto para RSA. RSA-PSS para firmas es otro esquema; una firma no es cifrar con clave privada. RSAES-PKCS1-v1_5 es un esquema legacy, con riesgos conocidos de oráculos de descifrado en implementaciones/contextos; preferir OAEP donde protocolo lo permite. No migrar unilateralmente un protocolo; planificar ambos extremos y versiones. En el curso se usa RSA-OAEP con SHA-256, MGF1-SHA256 y label público fijo, solo envolver una DEK. El backend genera RSA 2048 en memoria para el lab; fortaleza comparativa según NIST SP800-57 Rev5 ≈112 bits para RSA-2048, ≈128 para 3072. No asumir que 2048 bits RSA equivalen a AES-2048 ni comparar longitudes literalmente. Para selección actual revisar horizonte de seguridad y perfiles aplicables, además de transición PQ.

## 2. OAEP desglosado

Con longitud k de módulo en bytes, longitud hLen de hash y etiqueta L, M debe tener longitud mLen≤k−2hLen−2. Hash SHA-256 → hLen=32. OAEP calcula:

- lHash=Hash(L). PS es una cadena de ceros de longitud k−mLen−2hLen−2.
- DB=lHash||PS||0x01||M, de longitud k−hLen−1.
- seed=hLen bytes generados aleatoriamente según esquema.
- dbMask=MGF1(seed,k−hLen−1), maskedDB=DB XOR dbMask.
- seedMask=MGF1(maskedDB,hLen), maskedSeed=seed XOR seedMask.
- EM=0x00||maskedSeed||maskedDB; aplicar OS2IP, operación pública RSA y convertir a k bytes.

MGF1 utiliza hash de seed||contador de 32 bits big endian, para i=0…ceil(maskLen/hLen)−1, concatena y trunca. No es KDF de contraseña ni HMAC. La aleatorización hace que envolver la misma DEK con misma pública no dé necesariamente mismo ciphertext. Label es parámetro de dominio, si no coincide descifrado falla; no colocar secreto en label. No confundir algoritmo de hash principal con MGF1 ni aceptar cualquier valor negociado por usuario. Descodificación invierte máscaras, comprueba lHash, prefijo y separador conforme norma; errores deben gestionarse sin distinguir detalles al adversario. Se delegan a biblioteca, no se reproducen rutinas privadas de decodificación.

Ejemplo RSA 2048: k=256, SHA-256 hLen=32; máxima carga 190 bytes. Para DEK 32 bytes, PS=158 y DB=223 bytes. EM=1+32+223=256. RSA 3072 k=384, máxima 318. OAEP con SHA-512 hLen=64 en RSA 2048 admitiría 126 bytes. Más grande hash reduce capacidad; no cambiarlo arbitrariamente. Un archivo PDF de 200 KiB no cabe; dividirlo en muchas operaciones RSA no constituye un formato seguro ni eficiente.

## 3. Cifrado híbrido (DEK y destinatario)

```mermaid
flowchart LR
 M[Documento de aula] --> AES[AEAD con DEK fresca]
 D[DEK aleatoria de 32 bytes] --> AES
 D --> R[RSA-OAEP con pública destinatario]
 C[Contexto conocido] --> AES
 AES --> O[Sobre: nonce, C y tag, DEK envuelta]
 R --> O
 O --> U[Destinatario: unwrap privado y verificación AEAD]
```

Emisor obtiene clave pública auténtica del receptor (distribución/certificación futura). Genera DEK y cifra una sola vez por documento con AEAD, AAD de contexto. Envuelve DEK mediante pública RSA; sobre incluye versión, kid del receptor (en producción), algoritmo, nonce, wrapped DEK, ciphertext+tag. Destinatario autorizado busca privada correspondiente, desenvuelve (comprueba mapa/label), verifica AEAD contra contexto y devuelve plaintext. El programa [hibrido_rsa.py](codigo/hibrido_rsa.py) usa un único proceso, par RSA efímero, no persistencia ni identidad remota, label fijo y tenant AAD. No cifra archivos arbitrarios, máximo 64KiB.

Importante: cualquiera que tenga clave pública puede crear un sobre nuevo correcto para el receptor. Esto protege confidencialidad respecto de quien no posee privada, pero **no autentica al emisor**. Si el sistema requiere identidad del emisor, protocolo autenticado, firma digital o construcción formal de cifrado híbrido autenticado. Reusar clave RSA a largo plazo no da forward secrecy frente a compromiso posterior de esa clave y ciphertexts antiguos. TLS 1.3 usa acuerdos efímeros, no transporte RSA de clave en suites modernas; distinguir certificado RSA para firma de transporte RSA. Cifrado híbrido de documento y establecimiento de sesión son casos diferentes.

## 4. Interoperabilidad y errores

Clave pública SPKI, privada PKCS#8, PEM suele ser armadura Base64; DER binario ASN.1. Formato no prueba identidad ni secreto en sí. Un PEM privado sin cifrar puede ser leído por cualquiera con acceso; permisos, gestor de claves, rotación y backups protegidos. El aula no exporta claves. Un PKCS#8 cifrado depende de contraseña/KDF y política; no equivale HSM. Rechazar kid desconocido, tamaño de clave no permitido y ciphertext de longitud inválida. Un KMS puede usar OAEP con hashes y labels predefinidos: verificar contrato. No exponer ValueError de descifrado a cliente; errores observables y tiempo son riesgos. 
**Práctica [10-L](laboratorios/10L-rsa.md):** calcula capacidad, valida documento sintético, altera metadata, DEK envuelta o usa par distinto; todos deben rechazar. No extraer ni imprimir privadas. Discute cómo rotar destinatario sin reexponer plaintext; un rewrap requiere permisos y diseño de trust.
