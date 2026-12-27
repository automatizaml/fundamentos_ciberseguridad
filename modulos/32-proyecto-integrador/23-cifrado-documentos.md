# 23 · Cifrado autenticado: AES-GCM aplicado a documentos

Cifrar sin autenticar expone modificación no detectada. AES-GCM de cryptography entrega ciphertext y tag de autenticación; AAD se autentica pero no se cifra. En el proyecto el AAD canónico es lista ["lab32-document-v1",tenant,doc,version]. Por tanto, mover bytes a otro tenant, documento o versión invalida tag aunque se mantenga nonce y kid.

Cada escritura usa nonce aleatorio de 96 bits. Reutilizar nonce con misma llave compromete seguridad de GCM; generación aleatoria no significa probabilidad cero de colisión: limitar volumen por llave, medir y diseñar política de nonce/rotación en producción. No crear criptografía propia ni reutilizar llave de backup para documentos. Kid identifica versión de llave; descifrado busca llave concreta. Hash SHA-256 de bytes permite comprobar consistencia y vinculación de intención, no sustituye autenticación criptográfica ni firma de persona.

Flujo: validar entrada/permiso, abrir transacción, elegir versión, cifrar bytes con contexto, persistir nonce/ct/digest, evento y commit. En read: autorizar antes de traer bytes, validar tag, comparar digest, decodificar UTF-8 y responder no-store. Alteración => no entregar plaintext; error genérico, métricas y revisión.

Pruebas de AES-GCM: positivo de cifrar/descifrar, nonces diferentes, AAD por tenant/doc/version incorrecto, corrupción ciphertext, nueva llave con antigua disponible, inspección de CT sin marcador textual. No valida KMS, side channels ni cifrado de disco.
