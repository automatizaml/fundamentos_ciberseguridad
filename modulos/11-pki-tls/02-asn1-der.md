# 11.2 — ASN.1, DER, PEM, PKCS y estructura binaria de certificados

[Índice](README.md) · [Anterior](01-confianza.md) · [Siguiente](03-x509.md)

**Objetivos:** interpretar tipos, longitudes y representaciones; distinguir DER, PEM, SPKI, PKCS#8/12 y CSR; seguir la firma sobre bytes exactos y reconocer límites de un parser.

## ASN.1 no es un algoritmo de cifrado

Abstract Syntax Notation One define tipos y estructuras de datos. Reglas de codificación (BER, DER, CER, etc.) especifican cómo representan bytes. DER restringe BER a una representación distinguida, con longitudes definidas y canónicas, ordenación normativa para SET OF, codificación mínima de integer/longitud y reglas de tipos. Una firma digital se verifica sobre los octetos TBS especificados, no sobre texto reimpreso por openssl ni serialización JSON. Cambiar representación de un atributo puede modificar bytes firmados, incluso si una aplicación lo interpreta como texto similar. Usar parser de biblioteca; el lector TLV no implementa reglas de seguridad.

En TLV (tag,length,value), el tag describe clase, construido/primitivo y tipo. Para tags de número menor que 31, primer octeto: dos bits clase (universal, application, context-specific, private), bit constructed y cinco bits de número. Ejemplos 0x02 INTEGER, 0x03 BIT STRING, 0x04 OCTET STRING, 0x05 NULL, 0x06 OBJECT IDENTIFIER, 0x0c UTF8String, 0x13 PrintableString, 0x17 UTCTime, 0x18 GeneralizedTime, 0x30 SEQUENCE (universal construido), 0x31 SET. Context-specific [0] construido aparece como a0. Número de tag alto utiliza más octetos, fuera de nuestro modelo acotado.

Longitud corta: primer byte 0…127 es longitud de valor; larga: bit alto 1, siete bits indican cantidad de octetos de longitud big endian. 0x81 0x80 significa 128; 0x82 0x01 0x00 significa 256. La forma 0x81 0x01 es no mínima, no DER de longitud 1. 0x80 indicaría indefinida en ciertas BER, no DER. Longitud es valor, no incluye tag ni campos de longitud. Si declarada mayor que datos disponibles, rechazo. Ejemplo 30 03 02 01 7f: SEQUENCE longitud3 contiene INTEGER tag02 longitud1 valor 0x7f→127. Para 128 positivo se requiere 00 80 en INTEGER (complemento a dos, bit alto sería signo). DER exige eliminar octetos de signo redundantes.

## Estructura de certificado

Representación conceptual ASN.1:

```text
Certificate ::= SEQUENCE {
  tbsCertificate       TBSCertificate,
  signatureAlgorithm   AlgorithmIdentifier,
  signatureValue       BIT STRING
}
TBSCertificate ::= SEQUENCE {
  version              [0] EXPLICIT Version DEFAULT v1,
  serialNumber         INTEGER,
  signature            AlgorithmIdentifier,
  issuer               Name,
  validity             Validity,
  subject              Name,
  subjectPublicKeyInfo SubjectPublicKeyInfo,
  ... extensiones [3] para v3 ...
}
```

Nombres Distinguished Name son secuencias de RDN; cada RDN puede contener SET de atributos tipo/valor. No comparar solo texto CN ni asumir que orden de visualización de RFC4514 coincide con orden byte a byte. OID (Object Identifier) codifica arcos numéricos; los primeros dos se combinan, siguientes usan base128 y bit continuación. AlgorithmIdentifier incluye OID y parámetros cuando requeridos; no inferir curva o padding solo por longitud. BIT STRING comienza con conteo de bits no utilizados del último octeto; una clave pública puede contener representación ASN.1 adicional dentro del valor. OCTET STRING de extensión X.509 contiene DER de estructura específica de extensión.

El formato de firma ECDSA en certificado es típicamente DER SEQUENCE de dos INTEGER r,s dentro de BIT STRING. No confundir con concatenación r||s de tamaño fijo de otros protocolos. Certificados generados con ECDSA pueden variar en longitud al cambiar signo/longitud de r/s y serie. No verificar tamaño exacto de firma ECDSA como si fuera RSA fijo. Nuestro programa der_tlv.py lee cabecera externa y comprueba secuencia de tres tags, pero no reconoce campos semánticos o mínimos DER de todos los tipos, no prueba que certificado sea válido. Rechaza longitudes truncadas/indefinidas y límites; biblioteca x509 valida parseo y firma.

## PEM y formatos de clave

Base64 es representación de bytes, no cifrado. PEM textual usa fronteras con etiquetas de tipo (RFC 7468), seguido de base64. DER es binario. Un mismo certificado representado correctamente en DER y PEM tiene mismo fingerprint SHA256 DER. El texto de PEM puede variar por saltos de línea, sin que cambie DER decodificado.

| Objeto | Etiqueta textual habitual | Contenido |
|---|---|---|
| Certificado | CERTIFICATE | Certificado X.509 público |
| CSR | CERTIFICATE REQUEST | Solicitud firmada, no emitida |
| SPKI | PUBLIC KEY | AlgorithmIdentifier y pública |
| PKCS#8 | PRIVATE KEY | Información privada, normalmente sin cifrar |
| PKCS#8 cifrado | ENCRYPTED PRIVATE KEY | Privada cifrada con esquema de protección |
| PKCS#1 | RSA PRIVATE KEY | Estructura específica RSA |
| PKCS#12 | suelen ser binarios .p12/.pfx | Contenedor con bolsas (privadas, certificados) |

No imprimir privados con openssl pkey -text, ni convertir PFX real a PEM sin autorización y controles. El laboratorio crea solo privadas leaf temporales en directorio restringido y archivos 0600, elimina al salir; en Windows permisos POSIX no garantizan ACL. No hay borrado forense garantizado en SSD, snapshot ni memoria. No guardar material de laboratorio en repo. Clave pública coincidente: comparar DER de SPKI del certificado y pública derivada de privada bajo permisos de servicio; esta verificación no necesita imprimir privada o usar hash modulus que solo sirve RSA.

## Cálculo y diagnóstico

Para secuencia DER con valor 300 bytes: tag 30, longitud 82 01 2c, total 304 bytes. En base64 son 4·ceil(304/3)=408 caracteres ignorando envoltura y saltos. Un archivo DER y uno PEM no tienen por qué producir mismo hash de archivo; fingerprint X.509 se calcula sobre certificado DER. Ver [11-B](laboratorios/B-der.md) y catálogo OpenSSL. Cambia un TLV de prueba público y predice rechazo; no intentes escribir parser ASN.1 de seguridad.

**Fuentes:** R153 (textual encodings), R151 (estructura X.509), R154 (ASN.1 X.690 y PKCS#10), R164/R165.
