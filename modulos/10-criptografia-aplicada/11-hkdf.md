# 10.11 — KDF y HKDF: extracción, expansión y separación de claves

[Índice](README.md) · [Anterior](10-nonces.md) · [Siguiente](12-password-kdf.md)

**Objetivos:** explicar Extract/Expand de HKDF-SHA-256, reconstruir vector RFC 5869, separar dominios y derivar claves de material adecuado. Diferenciar derivación de contraseñas (10.12).

## 1. Por qué derivamos una clave

Un secreto compartido de ECDH no debería usarse sin perfil como clave AES: su representación puede no ser una cadena uniforme de bits para el modelo de uso; además necesitamos distintas claves para distintas funciones y direcciones. La codificación directa o truncamiento de un secreto no aporta separación de dominios ni extrae uniformidad bajo los supuestos de HKDF. Un sistema con clave maestra de alta entropía puede necesitar varias subclaves: para cifrar, MAC, wrapping o contexto separado. Usar misma clave para todo acopla garantías y aumenta alcance del compromiso. El concepto de pseudorandom function (PRF) permite transformar bajo condiciones un secreto a salidas que parecen aleatorias para quien no conoce material, y enlazar contextos de uso.

HKDF tiene dos fases. Input keying material IKM: datos de entrada que contienen suficiente entropía apropiada para el contexto. Salt: valor opcional, idealmente independiente del IKM y con propiedades de independencia cuando el modelo lo necesita; se trata normalmente como público, no sustituye IKM. Info: contexto público, vincula salida a aplicación, versión, algoritmo, dirección, identificador, transcript o propósito. Output keying material OKM: bytes derivados. El output debe guardarse y manejarse como secreto si lo es el IKM. No usar HKDF para ralentizar ataques a contraseñas, para eso hay KDF memoria/coste ajustable.

## 2. Extract

Para HMAC-SHA-256, HashLen=32 bytes. PRK=HMAC(salt,IKM). Si salt no se suministra, RFC 5869 define una cadena de HashLen ceros. No invertir los argumentos: salt es clave HMAC en Extract e IKM mensaje. Extraer busca una clave pseudoaleatoria de longitud HashLen bajo los supuestos relevantes. No crea entropía donde no hay, ni logra seguridad si IKM es conocido. El salt puede repetirse en ciertos perfiles de protocolo, a diferencia de nonce de AEAD; sigue las reglas del protocolo en vez de aplicar analogía general.

Ejemplo RFC 5869 A.1: IKM=0x0b repetido 22 veces, salt=000102030405060708090a0b0c, info=f0f1f2f3f4f5f6f7f8f9. PRK:
```text
077709362c2e32df0ddc3f0dc47bba6390b6c73bb50f9c3122ec844ad7c2b3e5
```
Material público de prueba, no usar como secreto real.

## 3. Expand

T(0) vacío. Para i=1,…,ceil(L/HashLen):
$$
T(i)=HMAC(PRK,T(i-1)||info||\mathrm{uint8}(i))
$$
OKM es concatenación de T(i) truncada a L bytes. El contador tiene un byte, por tanto máximo de HKDF-SHA-256 según RFC es 255·32=8160 bytes. (No autogenerar grandes streams de cifrado con HKDF). Para L=42 obtenemos dos bloques, primeros 32 bytes de T1 y primeros 10 de T2:

```text
T1=3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf
T2 prefijo=34007208d5b887185865
OKM=3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf34007208d5b887185865
```
El objeto HKDF de la biblioteca deriva una vez, crear uno nuevo para cada operación requerida. La función de aula reproduce dos fases con hmac sobre vector público; para material real de laboratorio usa `HKDF(...).derive`, no interfaz artesanal.

## 4. Separación de dominios y jerarquía

Supongamos clave raíz R generada criptográficamente y salt S de contexto de aprovisionamiento. info encuadra por ejemplo dominio curso10, tenant A y etiqueta encrypt o mac. Dos salidas distintas de 32 bytes tienen misma raíz y salt, pero contexto diferente. Separación se basa en construcción PRF y codificación inequívoca; no afirmar independencia si etiquetas pueden colisionar o si IKM expuesto. El programa `labels` usa `frame` con longitud. En un protocolo de sesión se requiere definir orden de participantes (iniciador, respondedor) sin que ambos inviertan orden al construir contexto y deriven claves distintas. Para canales bidireccionales, labels send-client/send-server, que son interpretadas de manera coordinada. Contexto de versión evita confundir formatos cuando cambian algoritmos. No usar un identificador de tenant arbitrario recibido sin comprobar autorización; la separación criptográfica no reemplaza control de acceso a la raíz.

Si K_root comprometida, sus derivaciones pueden calcularse salvo propiedades adicionales de ratchet/borrado/diseño. Comprometer una subclave no equivale en el modelo PRF a obtener raíz, pero la implementación puede exponer la raíz junto a la subclave. Las derivaciones no reemplazan un KMS/HSM ni políticas de ciclo de vida. Una DEK por documento puede ser generada aleatoriamente y envuelta de forma explícita; no siempre conviene derivarla determinísticamente. Rewrap, revocación y borrado de claves tienen diferentes capacidades si cada DEK se deriva de una raíz que se conserva. Diseñar según amenazas y retención.

En TLS 1.3 el key schedule usa HKDF con transcript, secretos y etiquetas específicas. El esquema de aula no implementa TLS, ni negociación, ni Finished; el módulo 11 explicará esa composición. En HPKE, HKDF etiquetado y encapsulación tienen contexto y suites definidos; no reemplazar implementaciones normalizadas por la demostración.

**Laboratorio [10-J](laboratorios/10J-hkdf.md):** calcula vector y longitud de expansión máxima; modifica info pública, salt y tamaño, compara a nivel booleano. Explica por qué pasar una contraseña a HKDF no es alternativa a Argon2id. Fuentes R136, R137, R124, RFC 8446 (R108).
