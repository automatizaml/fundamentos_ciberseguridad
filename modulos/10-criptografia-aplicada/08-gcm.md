# 10.8 — AES-GCM: contador y autenticación en GF(2^128)

[Índice](README.md) · [Anterior](07-modos-bloques.md) · [Siguiente](09-chacha-poly.md)

**Objetivos:** explicar derivación de H y J0, cifrado CTR, GHASH, etiqueta, AAD y límite de uso; verificar un vector público y rechazar modificaciones mediante API real. Basado en SP 800-38D de 2007 (R134; revisión anunciada). Perfil de curso: nonce 96 bits, etiqueta 128 bits, claves AES-256 para mensajes sintéticos.

## 1. Componentes

GCM (Galois/Counter Mode) usa el cifrador AES como permutación de 128 bits. Define H=E_K(0^128), subclave de autenticación derivada. Para nonce IV de 96 bits, definir J0=IV||0^31||1, es decir 12 bytes IV y 00000001. Para otras longitudes, la norma deriva J0 con GHASH y campo de longitud; no son parte del perfil. Generamos flujo con E_K(inc32(J0)) para primer bloque de datos, contador siguiente para posteriores, XOR con plaintext; el incremento afecta los 32 bits menos significativos según la definición. No usar E_K(J0) para cifrar primer bloque: es máscara de etiqueta.

Definir A=AAD (bytes asociados que quedan visibles), C=ciphertext sin etiqueta, longitudes en bits. Formar bloques de entrada GHASH: A rellenada con ceros hasta múltiplo de 128 bits, C rellenada por separado, y bloque final len(A)||len(C), ambos campos unsigned de 64 bits big endian. No añadir bloque extra de ceros si A o C ya alineados; padding GHASH no es PKCS#7, no cambia el ciphertext. El campo de longitudes permite distinguir distintas estructuras. Se calcula recurrencia con Y0=0:
$$
Y_i=(Y_{i-1}\oplus X_i)\cdot H
$$
donde multiplicación es en GF(2^128). Tag=T=MSB_t(E_K(J0) XOR GHASH_H(A,C)). Para nuestro perfil t=128. Esto no es HMAC sobre C ni SHA ni el mismo campo de AES. GHASH es polinomio evaluado en H y la etiqueta se enmascara con AES; GHASH expuesto sin la construcción no es un MAC adecuado. La interoperabilidad requiere misma etiqueta, nonce, orden de bytes, AAD y parámetros.

## 2. Multiplicación en el campo y orden de bits

GF(2^128) utiliza polinomio x^128+x^7+x^2+x+1. En el orden de bits descrito por el algoritmo de SP800-38D, bit más significativo representa coeficiente de término constante. La multiplicación de referencia recorre bits de X más significativo a menos, acumula Z XOR V si bit=1; desplaza V hacia la derecha, y si bit menos significativo era 1, XOR R=0xe1000000000000000000000000000000. Esta convención explica por qué la identidad multiplicativa en la representación de enteros es 1<<127, no 1. Confundir 0xe1 de esta convención con 0x87 de otras representaciones o con 0x1b de GF(256) rompe vectores.

Para un único bloque C de 16 bytes y A vacío, X1=C, X2=0^64||128 (últimos bytes 0000000000000080). Y2=(C·H XOR X2)·H. Todo se hace con XOR y producto de polinomios reducidos, no suma entera. Calcular manualmente los 128 pasos es laborioso, por eso se incluye [gcm_campo.py](codigo/gcm_campo.py) para valores públicos. Comprobar con backend separado, nunca usar rutina para proteger datos reales.

## 3. Vector público AES-128-GCM

K=16 bytes cero, IV=12 bytes cero, plaintext=16 bytes cero, A vacío. Valores públicos de prueba:
| Elemento | Hex |
|---|---|
| H=E_K(0^128) | 66e94bd4ef8a2c3b884cfa59ca342b2e |
| J0 | 00000000000000000000000000000001 |
| E_K(J0) | 58e2fccefa7e3061367f1d57a4e7455a |
| inc32(J0) | 00000000000000000000000000000002 |
| C | 0388dace60b6a392f328c2b971b2fe78 |
| Y2 | f38cbb1ad69223dcc3457ae5b6b0f885 |
| T | ab6e47d42cec13bdf53a67b21257bddf |

Comprobación XOR de Y2 y E(K,J0): f3 XOR 58=ab, 8c XOR e2=6e y así sucesivamente. Las claves cero y IV cero no son configuración de seguridad; son vectores reproducibles de la norma. En biblioteca `AESGCM.encrypt(nonce, plaintext, aad)` retorna C||T (etiqueta al final de 16 bytes), `decrypt` devuelve plaintext únicamente si autenticación correcta o lanza InvalidTag. No comparar tags manualmente ni cortar arbitrariamente los últimos bytes para ahorrar espacio. En API de bajo nivel, no consumir plaintext antes de verificar `finalize`; preferimos API AEAD de mensaje completo en este módulo.

## 4. AAD y fallos negativos

Una cabecera de sobre versionada (tenant_id, doc_id, algoritmo) se convierte en bytes canónicos desde contexto confiable. Si se lee el objeto D2 con ciphertext de D1, el tag no coincide con AAD que incluye D2. Si por error el software toma AAD de la propia cabecera no confiable de D1 en la lectura de D2, el tag puede pasar; falta comparación con contexto autorizado. AAD no oculta metadata. Si nombre de trabajador es sensible, no guardarlo en AAD visible; usar ID no directamente identificante y política de privacidad.

Cambiar un bit de C, tag, nonce, AAD o clave debe hacer fallar la apertura (salvo probabilidad de falsificación acotada bajo condiciones seguras). La etiqueta no evita replay de mismo ciphertext con mismo contexto; ver control de versión lógica y autorización. El laboratorio [10-F](laboratorios/10F-ghash.md) verifica el vector y [10-H](laboratorios/10H-aead.md) utiliza claves frescas locales. No se realiza criptoanálisis contra claves, ni pruebas a aplicaciones externas.

## 5. Por qué GCM necesita unicidad estricta

GCM requiere no repetir IV bajo la misma clave. Repetición implica mismo J0, misma secuencia de contador y misma máscara de etiqueta. Se pierde la condición que sustenta confidencialidad y autenticación; GHASH usa H fijo por clave y el secreto de la máscara ya no es independiente. No basta un nonce de 12 bytes tomado de un generador débil o una secuencia que vuelve a cero tras restauración. La siguiente lección de nonces analiza presupuestos y concurrencia.

SP 800-38D limita longitud de P por invocación a 2^39−256 bits (aprox. 64 GiB menos 32 bytes), no garantía de que cualquier biblioteca acepte tanto: APIs y memoria pueden limitar bastante antes. No acercarse a esos máximos sin perfil/protocolo, revisión de seguridad y control de volumen. La cota de autenticación depende de longitudes, número de invocaciones y verificaciones, además de tag. El curso limita cada mensaje real a 64 KiB y usa clave DEK nueva por operación; no implementa streaming GCM de archivo gigante.

**Preguntas:** ¿qué cambia si A se modifica pero C es idéntico? ¿por qué T debe ser comparado contra resultado sobre C, no plaintext? ¿qué riesgos aparecen cuando tamaño del ciphertext determina una longitud no acotada? R134, R137 y R149.
