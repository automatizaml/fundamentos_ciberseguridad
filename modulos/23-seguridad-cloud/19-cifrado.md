# Lección 19 — Cifrado en tránsito y reposo, DEK/KEK y envelope encryption

[Índice](README.md) · [Anterior](18-enlaces.md) · [Siguiente](20-kms.md)

Cifrado en tránsito protege comunicación entre endpoints autenticados; cifrado en reposo protege bytes almacenados bajo modelo de amenazas de llaves y autoridad. Server-side encryption usa clave gestionada por servicio/proveedor o cliente según modalidad; no equivale a cifrado de extremo a extremo ni impide lectura a usuario autorizado o aplicación comprometida. Client-side encryption protege antes de enviar a almacenamiento, pero aplicación/cliente debe custodiar claves, aplicar política de acceso y restauración. Para documentos de RRHH/firmas, distingue confidencialidad, integridad y evidencia criptográfica de firma.

Envelope encryption usa DEK para cifrar datos y KEK para envolver DEK. En vez de procesar grandes documentos en KMS, un servicio puede gestionar KEK y operaciones sobre DEK; los ciphertext y DEK envueltos viajan/almacenan juntos con identificador/version/contexto. El mecanismo y límites dependen KMS y biblioteca. AES-GCM usa nonce único por clave y AAD para asociar contexto autenticado (no cifrado). AAD no debe contener datos sensibles si se registra en servicio. Diseña contexto tenant, recurso, propósito y versión con codificación no ambigua; si se cambia contexto, descifrado debe fallar. No imprimir DEK/KEK, nonce o ciphertext de clientes.

~~~text
DEK aleatoria -> AES-GCM(documento, AAD) -> C + tag
KEK -> envolver DEK con contexto -> W + tag
almacenar C, W, nonces, metadata/key version
~~~

La práctica genera claves AES256 y nonces aleatorios de 12 bytes, cifrado GCM y wrap con otro dominio AAD; ambos en memoria, sólo documento ficticio 1 KiB máximo. KEK local simula función criptográfica; no HSM/KMS ni API. Rechazo InvalidTag al cambiar tenant, clave o byte de tag. No reutilizar esta implementación en producción; requiere formatos versionados, gestión de randomness/reuso, almacenamiento, límites de claves, permisos, trazabilidad, control de errores y biblioteca/servicio soportados. Rewrap de DEK permite cambiar KEK sin cifrar documento entero, pero no es igual a rotar DEK ni invalidar copias viejas.

## Práctica y evidencia

- [Laboratorio 16: envelope](laboratorios/16-envelope.md) · [Código](codigo/envelope.py)

Antes de ejecutar, anota decisión, supuesto, frontera de confianza y resultado negativo esperado. Contrasta con la salida local y separa lo que queda por evidenciar en staging.

## Referencias

R643, R644, R645 en el [catálogo de fuentes](../../docs/referencias.md).
