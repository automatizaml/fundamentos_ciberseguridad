# 17. Retículos, módulos polinómicos y ML-KEM: establecimiento de claves postcuántico

**Objetivo:** comprender estructura algebraica y operación KEM, observar encapsulación/decapsulación real y explicar rechazo implícito. FIPS 203 final, erratas y SP 800-227 (R187/R190).

## 1. De Learning With Errors a Module-LWE

Un problema lineal sin error b=A*s mod q suele resolverse mediante eliminación modular bajo condiciones de rango. Introducir error pequeño e produce b=A*s+e mod q: no se trata simplemente de resolver ecuación exacta, hay muchas soluciones y distribución. LWE asocia dificultad computacional a recuperar información oculta o distinguir muestras ruidosas de distribución apropiada bajo parámetros. Ring-LWE y Module-LWE aprovechan estructura de anillos y vectores/matrices de polinomios. No simplificar seguridad diciendo «retículo = cuadrícula gigante»; las reducciones y ataques (reducción de base, dual/primal, etc.) requieren análisis técnico de parámetros. No implementamos ataque ni sistema de claves artesanal.

ML-KEM trabaja con R_q=Z_q[X]/(X^256+1), q=3329 (primo), polinomios grado <256. Para multiplicar, x^256=-1, por tanto multiplicación negacíclica. El código reticulo.py usa juguete n=4, q=17: x³*x=x⁴≡-1≡16; (1+2x)(3+4x)=3+10x+8x² mod 17. Si a=(0,0,0,1), b=(0,1,0,0), producto (16,0,0,0) en representación de coeficientes. Se implementa convolución directa con signo cuando i+j≥n, no NTT de producción. 
Los algoritmos reales emplean Number Theoretic Transform (NTT), operaciones mod q y representación definida para acelerar multiplicaciones polinómicas; NTT no es FFT aproximada con floats. ML-KEM define NTT parcial y multiplicaciones de pares conforme a q, 256 y raíces apropiadas; q−1=3328 divisible por 256 pero no por 512, así que no se copia ingenuamente una FFT de longitud 512. El estándar especifica byte encoding, sampleos, compresión, límites y transformaciones; usar biblioteca comprobada.

## 2. Esqueleto de K-PKE (componente interno)

Describir operaciones conceptualmente en dominio polinómico (omitiendo NTT y encoding exacto):
- KeyGen genera seed matriz pública A y secretos s,e pequeños en distribución definida, t=A*s+e. Pública representa t y seed para regenerar A; privada incluye s.
- Para cifrar mensaje binario codificado μ (interno), se muestrean r,e1,e2, computa u=Aᵀr+e1, v=tᵀr+e2+μ codificada, aplica compresión según parámetros.
- Descifrar v−sᵀu cancela término principal A*s y deja μ más ruido: eᵀr + e2 − sᵀe1 más error de compresión. Se aproxima mensaje con rounding. La elección de parámetros controla probabilidad de error. 

K-PKE interno no es un esquema autónomo autorizado por FIPS 203 para cifrar archivos; ML-KEM usa transformaciones adicionales de encapsulación/decapsulación. No alimentar documentos directamente ni utilizar parámetros juguete. La capa algebraica se estudia para entender por qué la compresión y ruido son parte del diseño, no para construir criptografía de producción.

Para compresión x∈[0,q), Compress_d(x)≈redondeo(2^d*x/q) mod 2^d; Decompress_d(y)≈redondeo(q*y/2^d). Se mide error circular módulo q, no diferencia lineal ingenua cerca de 0/q. Código usa fórmulas enteras de rounding para q=3329 y verifica error máximo exhaustivamente por coeficiente (104 para d=4, 2 para d=10, 1 para d=11). El error de compresión de un coeficiente no es tasa de fallo total del KEM. FIPS define d_u/d_v según parámetro; no cambiar bits para reducir tráfico sin nuevo estándar.

## 3. KEM y transformación

KEM.KeyGen genera encapsulation key (ek) pública y decapsulation key (dk) privada. KEM.Encaps(ek) devuelve ciphertext c y shared secret K; KEM.Decaps(dk,c) produce K' para un encapsulado válido. Secretos no se envían directamente. En ML-KEM, generación incluye referencia/hash de pública y secreto de fallback z; la encapsulación deriva K y aleatoriedad de cifrado a partir de mensaje aleatorio de 32 bytes y hash de pública conforme al estándar; decapsulación descifra internamente a m', recalcula secretos y ciphertext esperado, compara con c, y elige resultado válido o valor de rechazo implícito derivado de z y c. Esto es conceptual, no pseudocódigo normativo. Debe hacerse sin revelar vía temporización cuál rama fue tomada. Para ciphertext de longitud correcta pero alterado, la API puede devolver un secreto de 32 bytes diferente, no un error explícito. Para entrada de longitud incorrecta se rechaza validación de entrada. No interpretar éxito de API de decap como autenticidad de peer; se requiere autenticación de pública y confirmación de claves conforme a protocolo, típicamente AEAD y transcript autenticados, y política de sesión.

| Parámetro FIPS 203 | Categoría NIST | ek bytes | dk bytes | ciphertext bytes | K bytes |
|---|---:|---:|---:|---:|---:|
| ML-KEM-512 | 1 | 800 | 1632 | 768 | 32 |
| ML-KEM-768 | 3 | 1184 | 2400 | 1088 | 32 |
| ML-KEM-1024 | 5 | 1568 | 3168 | 1568 | 32 |

Tamaños de representación normativa cruda (FIPS 203 tabla 3); PEM/DER, seed-based storage y wrappers añaden/cambian tamaño. El número 768 identifica conjunto, no longitud del secreto o nivel de seguridad en bits. Hacer presupuesto de red, latencia y memoria (certificados/handshake PQ pueden aumentar fragmentación). En TLS, usar perfil y biblioteca interoperable, no enviar KEM en socket manual ni construir combinador con XOR sin estándar. Un KEM no autentica a la otra entidad; atacante que sustituye ek sin autenticación puede participar en acuerdo. Usar protocolos revisados, binding de identidades/algoritmo y transcript, confirmación, KDF y AEAD. 
KEM se usa para establecimiento de clave, no firma digital. ML-DSA y SLH-DSA siguientes. Los usos PDF no adoptan ML-KEM para firmar. 
**Práctica:** [Q](laboratorios/Q-reticulo.md) y [R](laboratorios/R-kem.md). OpenSSL 3.5 genera tres pares ML-KEM, encapsula con pública y decapsula con privada en temporal (umask 077) y compara secretos sin imprimirlos. Al alterar un byte de ciphertext longitud correcta se obtiene secreto distinto (observado); al truncar, rechazo. Nunca ejecutar con claves o ciphertext de terceros. No hay TLS híbrido real ni cifrado de documentos.

Siguiente: [ML-DSA](18-ml-dsa.md).
