# 04. EdDSA, Ed25519 y separación de variantes

**Objetivo:** reconstruir conceptualmente generación, firma y verificación Ed25519, diferenciar PureEdDSA, Ed25519ctx y Ed25519ph y comprobar vector RFC 8032 (R171).

## 1. Curva y codificación

Ed25519 utiliza una curva twisted Edwards sobre Fp con p=2^255−19, grupo con punto base de orden primo L y cofactor 8. La clave privada habitual que entrega una API es una semilla de 32 bytes. La derivación interna aplica SHA-512 a semilla, toma una mitad con ajustes de bits (clamping) para formar escalar a y utiliza otra como prefijo secreto de nonce. La pública es A=[a]B. La codificación comprimida de punto usa coordenada y y bit de signo de x, de 32 octetos en orden definido por especificación; no es la concatenación X/Y de Weierstrass. No confundir Ed25519 (firma) con X25519 (acuerdo Diffie-Hellman), ni convertir claves indiscriminadamente.

## 2. Firma y verificación

Para variante Ed25519 pura sin contexto: r = SHA512(prefix || M) mod L, R=[r]B. k = SHA512(encode(R)||encode(A)||M) mod L, S=(r+k*a) mod L. Resultado enc(R)||enc(S), 64 octetos. Se usa aritmética de escalares modulo L y codificación canónica little-endian conforme a RFC. El verificador comprueba decodificación de puntos y escalar, recalcula k y comprueba relación de grupo entre [S]B, R y [k]A conforme a reglas de cofactor/validación. La igualdad conceptual [S]B=R+[k]A explica por qué una firma generada correctamente cumple: expansión lineal de S. Detalles de puntos de orden pequeño, codificaciones no canónicas y cofactor importan a seguridad e interoperabilidad; no reinventarlos en Python.

El nonce deriva del prefijo privado y mensaje; para misma semilla y mensaje en variante pura, Ed25519 es determinista. Dos firmas idénticas sobre mismo mensaje no prueban replay ilícito, ni dos firmas distintas prueba que hubo dos personas. El sistema de negocio debe vincular identificador, propósito y revisión. La generación aleatoria de semilla requiere CSPRNG, y el prefijo es material secreto. No imprimir ni almacenar en logs. El determinismo reduce dependencia de aleatoriedad nueva en cada operación, pero no reduce obligación de custodiar semilla y controlar fallos.

## 3. Variantes

PureEdDSA firma el mensaje completo mediante algoritmo (incluyendo hashing interno). Ed25519ctx incorpora contexto explícito conforme a dom2. Ed25519ph preprocesa mensaje con SHA-512 y emplea dominio diferente; no es equivalente a pasar manualmente el digest SHA512(M) a Ed25519 pura. No asumir que un HSM que solo acepta prehash hace Ed25519ph; verificar interfaz y algoritmo. Tampoco aplicar hash genérico «una vez» antes de toda firma; API puede recibir bytes o digest precomputado, con reglas diferentes. Por ejemplo, RSA-PSS con Prehashed(SHA256) requiere entrada exactamente digest bajo perfil acordado, no mismos bytes que RSA-PSS normal sobre digest.

Para documentos grandes, firmar un manifiesto que incluye digest puede ser diseño válido pero cambia objeto firmado; verificador debe recuperar original y comparar digest. Si formato prescribe firma sobre bytes exactos, usa formato especificado (CMS signedAttrs y digest de contenido). Documenta claramente objeto y perfil; no sustituir algoritmo por conveniencia de streaming.

## 4. Vector público RFC 8032

El repositorio reproduce el vector de mensaje vacío de RFC 8032 §7.1. La semilla de prueba está publicada en el estándar; no es secreto y nunca debe utilizarse con datos reales. El código deriva pública y firma mediante cryptography, compara 32 y 64 bytes completos con constantes normativas y prueba rechazo al cambiar a mensaje b'x'. Primeros ocho bytes pública d75a980182b10ab7; firma e5564300c360ac72. Coincidencia verifica una trayectoria con vector, no toda seguridad ni cumplimiento FIPS de biblioteca/backend.

Comprueba diferencia de tamaños: RSA-2048 firma 256 bytes, Ed25519 64, ECDSA P-256 variable DER o 64 en raw. Una representación base64 de 64 bytes con padding tiene 88 caracteres; JWS sin padding, 86. Que Ed25519 sea compacto no significa que el conjunto de lectores PDF, PKI o PSC de una jurisdicción acepte el algoritmo para determinado perfil. Selecciona por interoperabilidad y política de uso; la planificación PQ se aborda más adelante.

## 5. Aplicación y controles

Una firma de servicio Ed25519 sobre evento canónico puede ser útil como evidencia de integridad de bitácora. Restringe clave a ese dominio. Una firma de usuario en PDF con PKI utiliza certificados y perfil compatible con verificadores. No sustituyas uno por otro ni etiquetes un hash firmado por servicio como firma de persona. Si un actor cuenta con llave externa, se debe autenticar operación y vincular pública a identidad/rol mediante enrolamiento y auditoría. Al recibir una firma cruda, no derives algoritmo de longitud sola y no permitas que un header elija política.

**Práctica:** [D](laboratorios/D-edwards.md). Ejecuta vector, rechaza mensaje modificado, genera clave efímera nueva y comprueba determinismo solo para mensaje sintético. Explica diferencia entre test vector público y material de producción. Comparar firma válida de clave ajena rechazada por pin de pública.

Siguiente: [representación y canonización](05-canonizacion.md).
