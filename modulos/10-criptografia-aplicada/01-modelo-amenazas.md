# 10.1 — Qué protege cada mecanismo: modelo de amenazas, API y límites

[Índice](README.md) · [Siguiente](02-sha256.md)

**Objetivos:** seleccionar primitiva a partir de una propiedad y un adversario; distinguir codificación, hash, autenticación, cifrado, firma y derivación; justificar límites respecto de acceso autorizado y disponibilidad. Prerrequisito: módulo 09.

## 1. La pregunta de diseño no es «¿qué algoritmo es más fuerte?»

Considera un sistema multiempresa que guarda contratos en PostgreSQL y un object store, resuelve consultas sobre documentos, permite acceso vía API y registra evidencias para firma electrónica. Hay cinco actores: usuario del tenant A, usuario del tenant B, proceso de API autorizado, operador de copias y proveedor de infraestructura. Un atacante puede robar un volcado, modificar un objeto, repetir un webhook válido, leer un log o conseguir permisos del servicio. Cada escenario cambia la propiedad necesaria.

| Escenario | Control criptográfico | Condición adicional |
|---|---|---|
| Copia de base de datos robada | AEAD y clave fuera de la base | Identidad de servicio y permisos del KMS |
| Objeto cambiado por error | Digest comparado con referencia confiable | Proteger la referencia y la identidad del objeto |
| Objeto cambiado deliberadamente | AEAD, MAC o firma según quién verifica | Referencia de contexto autenticada |
| Webhook falsificado | HMAC sobre bytes inequívocos | Clave compartida por emisor, replay e idempotencia |
| Acceso a documento de otro tenant | Separación de AAD y claves | Autorización y RLS antes de descifrar |
| Evidencia que verifican terceros | Firma digital + contexto y cadena de confianza | Validación de identidad, vigencia, política y tiempo |
| Vuelco con verificadores de contraseña | Argon2id / KDF para contraseña | Salt por registro y coste calibrado |
| Clave de datos comprometida | Alcance reducido, rotación y plan de migración | Investigación, revocación, restauración |

Una amenaza a disponibilidad no se resuelve porque los datos estén cifrados. Una aplicación con acceso legítimo a la clave puede leer lo que está autorizada a descifrar; si esa identidad queda comprometida, el almacenamiento cifrado no lo impide. Separar cifrado de disco, cifrado de base, cifrado de campo y cifrado de extremo a extremo: protegen puntos de la trayectoria distintos. El cifrado de disco contra pérdida del volumen no protege frente a SQL ejecutado sobre un volumen montado. El cifrado de campo restringe lo que queda visible en el volcado, pero puede romper índices, búsquedas y RAG; no promete confidencialidad frente al servicio que suministra la inferencia.

## 2. Cinco contratos criptográficos separados

Sobre bytes M, clave K, nonce N y datos asociados A:

- Hash H(M)→d. Determinista, no usa secreto. Pretende que preimágenes, segundas preimágenes y colisiones sean costosas en el modelo apropiado. Cualquiera que pueda cambiar M y d simultáneamente elude un control puramente hash.
- MAC MAC_K(M)→t, Verify_K(M,t)→sí/no. Ofrece autenticación/integridad para los poseedores de K; cualquiera con K puede generar t. No demuestra a un tercero quién específico originó M.
- Cifrado autenticado AEAD. Seal(K,N,A,M)→C,T; Open(K,N,A,C,T)→M o error. Oculta M (salvo longitud y metadatos que permita el formato) y verifica integridad de C y A. N y A suelen ser públicos. No valida identidad del solicitante ni impide repetir un mensaje auténtico.
- Firma Sign(sk,M)→s, Verify(pk,M,s). Verificación con clave pública; no implica secreto de M, ni identidad social o jurídica sin asociar pk a una persona/organización. Se desarrollará en módulo 12.
- KDF Derive(material, salt, contexto, longitud)→bytes. Transforma material de entrada apto para el propósito; no convierte una contraseña débil en clave uniformemente aleatoria por magia. Diferenciar KDF de contraseña y KDF para material de alta entropía.

El caso de uso exige una política de contexto. Si A contiene tenant, tipo de registro, identificador y versión, una etiqueta válida para A no debería validar con B. La aplicación calcula A desde la sesión autorizada y fila esperada, no simplemente desde campos reenviados por quien presenta el ciphertext. Si un usuario cambia simultáneamente el identificador y la consulta de lectura sin autorización, la verificación criptográfica puede ser correcta para el objeto ajeno; eso constituye un fallo de autorización.

## 3. Seguridad computacional e interfaces de error

IND-CPA formaliza, bajo las condiciones del esquema, si un adversario puede distinguir cifrados de mensajes que elige, de igual longitud. La confidencialidad frente a modificaciones adaptativas demanda propiedades más fuertes; en cifrado autenticado interesa además que no sea factible producir un ciphertext nuevo aceptado sin conocer la clave. No basta que «el texto parezca aleatorio». Modos sin autenticación pueden tener confidencialidad bajo condiciones de nonce/IV y aun permitir modificaciones. Un hash con buena apariencia puede ser susceptible a colisiones elegidas; una prueba de dispersión no reemplaza criptoanálisis.

Seguridad de una primitiva, seguridad de composición y seguridad de implementación difieren. Por ejemplo AES-256 es un cifrador de bloque de 128 bits. Usarlo en ECB, repetir nonces GCM con la misma clave, poner K en un repositorio o no validar AAD invalida propiedades del sistema, sin que haya que atacar AES. Una implementación puede filtrar información por duración, caché, potencia, errores o mensajes de depuración. No escribir rutinas criptográficas de producción en Python de aula.

Contrato de fallos: primero validar tamaño, versión y algoritmo permitido; autorizar al solicitante; obtener la clave adecuada; efectuar verificación o descifrado usando la biblioteca; solamente después interpretar contenido o confirmarlo. En la frontera pública, error uniforme de procesamiento, sin informar si falló etiqueta, unwrap, padding o versión interna. En telemetría interna, categoría mínima sin bytes sensibles. No afirmar que un error uniforme garantiza tiempo constante; evitas una clase de filtración, no todas.

## 4. Cálculo concreto de coste y espacio

Una AEAD con nonce de 12 bytes y etiqueta de 16 añade 28 bytes por registro además de cabecera y envoltura de clave. Para M de 100 bytes, el cuerpo C||T mide 116; junto con N, 128. Si el protocolo empaqueta 128 bytes en Base64 estándar, ocupa 4·ceil(128/3)=172 caracteres con padding. Por 1 millón de elementos, solo N y T añaden 28 MB decimales, sin índice ni Base64. Si cada objeto además tiene una DEK de 32 bytes envuelta por AES-KW (40 bytes), se añaden otros 40 MB. Esta sobrecarga es modesta para archivos de MB y relevante para valores de pocos bytes. Nunca eliminar autenticación para reducirla.

Para una etiqueta ideal de t bits, la aproximación muy gruesa de acierto en q intentos independientes es q/2^t cuando q≪2^t; en una AEAD real la cota depende también de longitud, número de mensajes y estructura del autenticador. Con t=128 no se promete automáticamente 128 bits de fuerza bajo cualquier volumen o mala gestión de nonces. Limitar intentos, tamaños, vigencia y criptoperiodo.

## 5. Capas del portal

```mermaid
flowchart LR
 U[Usuario autenticado] --> P[Autorización tenant y objeto]
 P --> A[Servicio documental]
 A --> K[Gestor de claves con permisos]
 A --> D[(Metadatos y sobre cifrado)]
 A --> S[Auditoría sin secretos]
```

El servicio nunca necesita exponer las claves a SQL ni al cliente. El proveedor de base contiene ciphertext, nonce, clave envuelta y metadata versionada; el gestor de claves gobierna quién puede desenvolver. La autorización sigue siendo condición. Cifrar no reemplaza backups, restauraciones ni revocación de sesiones. El módulo 11 añadirá TLS para el tránsito, el 12 firmas y transición postcuántica; no duplicaremos sus prácticas.

**Consolidación:** elige para tres amenazas del caso anterior: volcado, evento repetido, acceso cruzado. Define mensaje, clave, contexto confiable, evidencia, fallo que debe rechazarse y amenaza residual. Compara con el laboratorio de sobre [10-N](laboratorios/10N-envelope.md).

**Fuentes:** R124, R130 (hash), R132 (HMAC), R134–R137, R143–R145. Las recomendaciones son de diseño, deben contrastarse con la normativa e infraestructura específica.
