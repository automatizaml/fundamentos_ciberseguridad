# 11.1 — PKI: de la criptografía asimétrica a una identidad verificable

[Índice](README.md) · [Siguiente](02-asn1-der.md)

**Objetivos:** distinguir autenticación, confianza, prueba de posesión y autorización; explicar raíz, CA intermedia, entidad final, repositorio y políticas; identificar amenazas residuales. Prerrequisitos: matemáticas y cifrado de módulos 09–10.

## El problema que no resolvía X25519 por sí solo

Dos participantes pueden calcular un secreto mediante intercambio de claves. Si un tercero sustituye las claves públicas durante el establecimiento, la igualdad algebraica no demuestra con quién se está comunicando cada parte. Una infraestructura de clave pública (PKI) establece mecanismos para verificar asociaciones entre nombres/identidades y claves públicas en un contexto. El certificado es una afirmación firmada por un emisor, no un archivo que por su mera presencia haga confiable una conexión.

Supongamos un cliente que consulta un portal de gestión documental por HTTPS. El cliente ya conoce la identidad de referencia prevista: portal.test en nuestro laboratorio; la obtiene de configuración o URL, no de la declaración que presenta el servidor. El servidor envía certificado público con SAN portal.test y clave pública K_pub. Una CA firmó los datos TBS (to be signed) del certificado. El cliente verifica la firma de CA y la cadena de confianza; comprueba nombre, fechas, restricciones, uso y política. Después, el protocolo TLS acredita que el interlocutor controla la clave privada correspondiente mediante firma del contexto de handshake (TLS 1.3). Tener una copia del certificado público no permite hacerse pasar por quien posee la privada.

Hay cuatro preguntas separadas:
1. ¿El certificado fue emitido por una cadena aceptable? (validación de ruta).
2. ¿Presenta la identidad que espero? (SAN, perfil de nombre).
3. ¿El interlocutor posee la privada correspondiente y autentica este handshake? (CertificateVerify/Finished).
4. ¿La identidad autenticada tiene permiso para la operación de negocio? (autorización, RLS, roles).

Si cualquiera falla, no se entrega el documento. La conexión TLS auténtica con portal.test no prueba que el usuario tiene permiso de leer expedientes de otra empresa, que un sitio legítimo no está comprometido ni que una transacción de negocio es válida. La firma de certificado tampoco firma el documento PDF del usuario; las firmas de contenido se estudiarán en el módulo 12.

## Entidades y fronteras de confianza

```mermaid
flowchart TD
 R[Ancla de confianza local: raíz] --> I[CA emisora intermedia]
 I --> S[Certificado servidor portal.test]
 I --> C[Certificado cliente servicio A]
 S --> V[Validador: identidad y política]
 C --> V
 R --> V
 V --> A[Aplicación: autorización separada]
```

- Titular de clave: genera y protege la privada; solicita asociación de identidad mediante CSR.
- RA (registration authority): comprueba derecho a identidad bajo política de emisión; puede estar separada de operación de CA.
- CA: firma certificados y publica estado/revocación. Su privada tiene autoridad de emisión: el impacto de compromiso es mayor que una privada de servidor.
- Repositorio: distribuye certificados, CRL y metadatos. Son objetos públicos firmados pero publicación no equivale a confianza.
- Relying party: validador que selecciona anclas, tiempo, propósito, políticas, identidad y decisión.
- Trust anchor: información de CA confiada fuera de banda; a menudo certificado raíz autofirmado en almacén aprobado. La autofirma permite estructura consistente y ciertos chequeos, pero no crea confianza. Un atacante puede autofirmar cualquier raíz. Lo decisivo es la distribución/autorización del ancla.

La cadena de laboratorio consta de raíz con pathLen=1, intermedia con pathLen=0 y servidor final. La raíz firma la intermedia, esta firma el certificado servidor. El servidor suele presentar hoja e intermedias necesarias; el cliente dispone raíz local. En la Web PKI, el navegador utiliza almacén de raíces administrado y políticas del ecosistema. En una PKI privada, se distribuye cuidadosamente un ancla a aplicaciones/dispositivos autorizados. No convertir una CA de aula en raíz del SO o navegador.

## Raíz offline e intermedia delegada

Raíz offline: privada bajo custodia con operaciones infrecuentes, aprobación dual según riesgo, copias protegidas y plan de recuperación. Una CA intermedia operativa puede emitir certificados de vida corta, bajo perfiles y auditoría. Comprometer raíz puede invalidar confianza global; comprometer intermedia permite emisiones dentro de su alcance y requiere revocar/cambiar cadena; comprometer hoja permite suplantar servicio bajo condiciones de validez/posesión de clave y capacidad de posicionarse. Segregar privada de CA de aplicación, evitar montar raíz en contenedores de servidores comunes.

Una única CA para todo parece simple pero mezcla autoridad de autenticación de servidores, dispositivos, empleados y firmas. Separar perfiles, jerarquías/anclas o restricciones por función. Por ejemplo una CA interna de microservicios no debe ser automáticamente aceptada para identificar cualquier sitio Internet; limitar store al servicio y propósito esperado. pathLen restringe profundidad de CA no autoemitidas, no cantidad de hojas ni nombres autorizados; nameConstraints y políticas limitan aspectos diferentes. Ver 11.5.

## Certificado público y confidencialidad

Los bytes DER/PEM del certificado contienen identidad, pública, validez, emisor, serie y extensiones. La privada nunca viaja dentro del certificado X.509. Un PKCS#12 puede empaquetar certificado + privada + cadena y, a diferencia de solo certificado, requiere protección y privilegios. No confundir extensión de archivo (.cer, .crt, .pem, .pfx) con contenido. No copiar claves desde un servidor para diagnosticar handshake. Un certificado de validación de dominio acredita control conforme reglas CA; no acredita por sí solo solvencia comercial, autorización de usuario ni aprobación gubernamental.

## Arquitectura SaaS

Nginx en perímetro puede terminar TLS con certificado del portal. Backend FastAPI puede usar TLS/mTLS interno según amenaza y topología. PostgreSQL y colas tienen conexiones propias y certificados distintos; un tráfico protegido entre usuario y proxy no protege los tramos posteriores ni los datos en reposo. Un proxy con privada autorizada puede ver plaintext; decide dónde termina frontera de confianza, registra mínimos y no propagues headers de identidad de clientes no autenticados. El objetivo no es que cada enlace diga SSL sino verificar el nombre y CA del extremo esperado, impedir fallback y mantener disponibilidad cuando rota el material.

**Práctica:** modelo [pki.py](codigo/pki.py) y [11-A](laboratorios/A-pki.md). Documenta roles, distribución de raíz y dos amenazas que no resuelve TLS. Usa exclusivamente identificadores .test, sin registrar dominios ni instalar raíces.

**Fuentes:** R151 (RFC 5280), R152 (identidad de servicio), R157 (TLS 1.3), R124.
