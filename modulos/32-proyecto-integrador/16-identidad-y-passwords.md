# 16 · Identidades, almacenamiento de contraseñas y onboarding

Una contraseña nunca se almacena como texto ni cifrada para recuperarla. Se deriva con sal aleatoria y KDF costosa. El aula usa hashlib.scrypt N=2^15, r=8, p=1, salida 32 bytes, sal 16 bytes, límite de memoria explícito. Es un parámetro de demostración probado aquí; evaluar política contemporánea de OWASP, recursos y Argon2id/scrypt según entorno, no declararlo parámetro universal de producción.

La sal no es secreto. Evita igualdad de hash para mismo password y dificulta precomputación. Verificación usa comparación mediante hmac.compare_digest. La ruta de credencial no existente ejecuta KDF dummy para evitar diferencia gruesa de trabajo; no garantiza indistinguibilidad temporal absoluta. Errores desconocido/equivocado iguales. Rate limit fijo de 8/min por nombre conocido y bucket compartido para desconocidos de un catálogo cerrado; evita crecimiento por nombres arbitrarios en aula. No es defensa distribuida, no cubre botnets ni actualiza políticas de producción.

En producto, preferir IdP/OIDC verificado, MFA resistente a phishing, recuperación segura, gestión de altas/bajas, roles, bloqueo basado en riesgo y control de abuso; no replicar el seed de 6 usuarios como sistema de registro real. La cuenta del tenant y su actor son entidades distintas.

[L06](laboratorios/L06-identidad.md): hashes distintos y credenciales negativas; comprobar respuestas 401/429 y discutir costo de KDF. Nunca publicar el archivo de passwords de fixture.
