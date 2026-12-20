# 11.4 — Solicitud PKCS#10, emisión CA y perfiles de certificación

[Índice](README.md) · [Anterior](03-x509.md) · [Siguiente](05-validacion-rutas.md)

**Objetivos:** explicar proof of possession de CSR, construir solicitud y emisión autorizada con biblioteca; separar verificación de firma, autorización de nombre y decisión del emisor.

## Proceso de emisión

1. Titular crea par de claves en frontera apropiada (HSM, KMS, servicio aislado o almacenamiento protegido), evita transmitir privada.
2. Construye CertificationRequestInfo con versión 0, subject, subjectPKInfo, atributos, incluyendo extensionRequest si necesita SAN u otras.
3. Firma bytes DER de CertificationRequestInfo con privada, usando algoritmo apto.
4. CA/RA recibe CSR pública, verifica firma con pública contenida: prueba posesión de privada al momento de firma, no prueba derecho al dominio, tenant, CA o rol.
5. CA valida derechos y política: identidad de referencia, restricciones, perfil, algoritmo, tiempos, autorización vigente. Construye su propio TBSCertificate con serie, issuer, fechas, extensions gobernadas.
6. CA firma con privada de emisor, entrega leaf e intermedias necesarias; titular compara SPKI con su privada y publica cadena en punto autorizado. Valida conexión antes de declarar listo.

```mermaid
sequenceDiagram
 participant T as Titular
 participant R as RA/CA
 participant V as Validador
 T->>T: Genera par, privada queda local
 T->>R: CSR con pública y firma
 R->>R: Prueba posesión y autoriza nombre/perfil
 R-->>T: Certificado y cadena
 T->>V: Certificado público en handshake
 V->>V: Confianza, nombre y prueba de posesión TLS
```

CSR no contiene serie de certificado, autoridad firmante asignada, periodo de validez ni garantía de emisión. Una petición de extensión es solicitud no confiable: si pide basicConstraints ca=true o keyCertSign, CA no debe copiar ciegamente. Una vulnerabilidad en motor de emisión puede conceder autoridad CA a titular ordinario. Es importante incluso en PKI privada para dispositivos. El código csr.py solo admite SAN portal.test de tipo DNS exacto, verifica firma, impide otras extensiones (incluida BC ca=true) y emite construyendo perfil propio. CA no recibe privada del solicitante. El campo subject CN se reconstruye; ni CN del solicitante ni SAN fuera de lista determinan emisión.

## Política y perfiles

Una CP (Certificate Policy) define reglas y comunidad de uso; CPS (Certification Practice Statement) describe prácticas operativas de CA. CA pública para TLS debe cumplir políticas de CA/Browser Forum y programas de raíces, además de estándares. PKI interna puede usar perfiles distintos, pero política debe definir quién autoriza y qué se acepta. No copiar plazos de PKI aula (raíz 30 días, CA 14, leaf 7 días) a producción: son simplificados para pruebas, no normativa ni recomendación universal.

Perfil servidor: SAN de servicios permitidos, EKU serverAuth, KU adecuada, BC ca=false, algoritmo/pública permitidos, lifetime conforme política, serie única, SKI/AKI. Perfil cliente: identidad de entidad/persona/workload (URI/DNS u otro según protocolo), EKU clientAuth, CA de alcance permitido, revocación y ciclo de vida. Perfil CA: BC ca=true crítico, KU keyCertSign/cRLSign, restricción de profundidad/nombre/política, control de emisión y auditoría. Evitar reutilización de privadas entre funciones. CA de laboratorio usa EC P-256 con ECDSA-SHA256, no implica certificar cumplimiento. RSA en producción exige parámetros actuales según política y protocolo; comparar fuerza estimada, no bits literalmente.

## Aprobación y renovación

Un cambio de clave (rekey) implica CSR nueva y cert distinto. Renovación puede usar clave nueva o misma según política; para clave comprometida, nunca reusar. Revocar certificado previo cuando corresponda, contabilizar clientes que confían/pinnean SPKI, retirar hojas antiguas y copias. Automatizar cuando sea posible, no acoplar renovación a regenerar CA. Si CA pierde privada, todavía se puede verificar firmas previas mientras ancla válida, pero emisión/CRL nuevas requieren continuidad. Compromiso CA implica evaluar toda jerarquía y anclas distribuidas.

## Práctica de verificación

openssl req -verify -noout comprueba firma CSR, no legitima SAN. Wrapper de aula [openssl_lab.py](codigo/openssl_lab.py) genera y destruye archivos en directorio temporal. [11-C](laboratorios/C-csr.md) prueba firma, emisión y rechazo de solicitud de CA/nombre diferente. Para evidencias usar pública y hash o booleano; no imprimir privadas.

**Fuentes:** R154 (RFC 2986), R151, R163 (CA/B Forum), R164.
