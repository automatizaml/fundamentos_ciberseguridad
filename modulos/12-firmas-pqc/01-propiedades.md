# 01. De la criptografía a la evidencia: qué significa firmar

**Competencia observable:** determinar qué acredita una firma digital válida, qué fuentes de confianza necesita y qué hechos de negocio siguen sin estar demostrados.

## 1. El objeto que se está firmando

Un sistema de firma realiza al menos tres decisiones: qué representación exacta de información se autoriza, quién puede autorizarla y qué mecanismo permite verificarla posteriormente. En el caso de un contrato PDF, la representación puede ser una revisión binaria de archivo; en una API, una secuencia de bytes canónica; en un registro de aprobación, un manifiesto que incluye hash, identificadores, versión de documento, alcance y propósito. Cambiar uno de esos elementos debe cambiar la entrada protegida. El identificador de archivo por sí solo no garantiza que los bytes recuperados en el futuro coincidan.

Definimos un esquema de firma como tres algoritmos: Gen produce par (sk,pk), Sign(sk,m) produce firma σ, Verify(pk,m,σ) devuelve aceptación o rechazo. La corrección exige que una firma bien creada sobre m y su clave correspondiente se verifique. La seguridad habitual frente a falsificación (EUF-CMA) exige que resulte computacionalmente inviable generar firma válida de un mensaje nuevo sin la privada, incluso tras obtener firmas de mensajes escogidos. No asegura anonimato, confidencialidad, disponibilidad ni consentimiento humano.

En esta definición el mensaje m puede incluir contexto para impedir que el mismo artefacto tenga significado distinto en otro protocolo. Un hash desnudo de un documento no contiene necesariamente identidad del cliente, tenant, revisión, intención o destinatario. Una firma de un mensaje que solo dice «sí» no debería viajar a una operación diferente.

```mermaid
flowchart LR
 M["Bytes exactos + contexto"] --> S["Algoritmo de firma"]
 K["Clave privada custodiada"] --> S
 S --> F["Firma + metadatos"]
 M --> V["Verificación matemática"]
 F --> V
 P["Clave pública confiable"] --> V
 V --> T["Ruta, política, identidad, estado"]
 T --> A["Decisión de negocio y evidencia"]
```

## 2. Hash, MAC, firma y firma electrónica

| Mecanismo | Secreto/clave | Quién verifica | Afirmación posible y límites |
|---|---|---|---|
| SHA-256 | Ninguna | Cualquiera | Comparar contenido contra digest previamente auténtico; cualquiera recalcula |
| HMAC | Secreto compartido | Poseedor del secreto | Integridad/autenticidad entre poseedores; cualquiera de ellos puede producir el MAC |
| Firma digital | Privada de firmante/publica de verificador | Parte con pública auténtica | Posesión de privada al firmar bajo supuestos; no prueba por sí sola que una persona expresó aceptación |
| Cifrado AEAD | Clave simétrica | Parte con clave | Confidencialidad e integridad de un mensaje; no autoría individual verificable públicamente |
| Firma electrónica | Categoría de proceso jurídico/tecnológico | Receptor según procedimiento | Identificación y evidencia según norma aplicable; puede o no usar firma digital |

La elección depende de quién tiene que verificar, cuándo y contra qué adversario. Un servicio que emplea HMAC para una webhook authenticada no necesita necesariamente firma asimétrica. Un documento que será examinado por otra empresa años después requiere evidencia que pueda conservarse y comprobarse con una política conocida. La firma digital no «cifra con la privada» de forma general: esa simplificación ni describe ECDSA, EdDSA, ML-DSA o SLH-DSA, ni representa correctamente RSA-PSS. El mensaje puede seguir en claro. La firma es una función con reglas específicas de codificación, algoritmos y claves.

## 3. Capas de verificación

Supongamos que llega un artefacto que incluye un PDF, un certificado y un CMS. Cualquier persona puede generar su propio certificado autofirmado y firmar un PDF local. Una comprobación matemática válida no convierte ese certificado en una identidad reconocida. El módulo 11 explicó anclas y rutas. Aquí se añade perfil de firma, rol de firmante, política de validación, fecha de referencia, estado de revocación y autorización del acto.

| Capa | Pregunta | Evidencia |
|---|---|---|
| Formato y cobertura | ¿Qué bytes cubre? | ByteRange, revision, payload o manifiesto |
| Integridad | ¿Han cambiado esos bytes? | Digest y verificación de firma |
| Identidad | ¿Quién controla la clave? | Certificado, emisor, camino de confianza e identidad verificada |
| Estado | ¿Era aceptable en fecha pertinente? | Certificado, CRL/OCSP, evidencia de tiempo, algoritmos |
| Intención | ¿Se aprobó ese contenido y alcance? | Acción explícita, texto presentado, identificación autenticada, contexto |
| Autoridad | ¿Podía ese sujeto comprometer a esa entidad? | Rol, representación, poderes, política independiente |
| Preservación | ¿Podré reproducir el análisis? | Original, evidencia, política y medios de conservación |

Ejemplo: el servicio A firma un manifiesto que declara que usuario U aceptó revisión 3. La validación demuestra que el servicio, cuya clave está vinculada a A, produjo esa afirmación. No prueba que U poseía la clave de A, ni excluye que un administrador abusara de la API o que U estuviera bajo coacción. Para evaluar evidencia se necesita examinar controles de identificación, registro de intención, acceso a clave, segregación, fecha, auditoría y verificación independiente. La afirmación debe ser honesta: «sello del servicio sobre evidencia del acto», no «firma digital del usuario» cuando la clave no es suya.

## 4. Modelo de amenazas de un sistema documental

Considera atacante remoto, titular de sesión comprometida, actor interno con acceso a datos, administrador de almacenamiento, error operativo y proveedor externo. Si el atacante puede cambiar documento entre previsualización y aceptación hay una discrepancia entre lo visto y lo firmado. Si puede sustituir pública por otra en el verificador, firma y contenido falsos pueden validar matemáticamente con su clave. Si puede pedir a un servicio firmar cualquier hash sin restricción de contexto, la restricción de clave no resuelve la política de aplicación. Si puede borrar un evento de la base, un hash encadenado que controla por completo puede ser recalculado. El diseño requiere anclas independientes y controles de acceso.

En la práctica de esta unidad se construyen firmas válidas en biblioteca y se modifica un mensaje de aula para confirmar rechazo. No se trata de explotar servicios; es comprobación defensiva de invariantes. Se prueba también algoritmo desconocido, clave ajena, firma ausente, contexto diferente y política de aprobación. Se conservan bytes originales, no capturas de pantalla como reemplazo del objeto.

## 5. Selección inicial

FIPS 186-5 (R169) define perfiles clásicos y RFC específicos detallan formato. El tamaño de firma, costo de CPU, compatibilidad de lectores, algoritmo de certificación, uso de hardware y vigencia prevista afectan selección. Para firmas de larga duración, además se necesita plan de transición postcuántica. No seleccionar algoritmo por «mayor número de bits» sin comprender sistema de seguridad y tamaños de formato. Los niveles de seguridad de RSA, curvas y retículos no se comparan directamente por bits de clave.

**Práctica:** [A](laboratorios/A-firmas.md), comparar firmas RSA-PSS, ECDSA P-256 y Ed25519. Construye una tabla con tamaño, buen resultado y dos negativas. No imprimas privadas; generar claves nuevas en cada prueba y repetir con mensaje distinto. Explica por escrito por qué una firma válida de la autoridad de aula no acredita una firma legal avanzada.

Siguiente: [RSA-PSS](02-rsa-pss.md).
