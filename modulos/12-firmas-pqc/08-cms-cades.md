# 08. CMS SignedData, atributos firmados y vinculación de certificado (CAdES)

**Objetivo:** comprender contenido, atributos, algoritmos, certificados, firma y verificación CMS; contrastar CMS simple y atributo ESS mediante OpenSSL. RFC 5652, RFC 5035, ETSI EN 319 122-1 (R174).

## 1. Capas ASN.1

CMS (Cryptographic Message Syntax) define tipos de contenido, por ejemplo SignedData, EnvelopedData (cifrado), DigestedData y otros. No es criptografía por sí solo, especifica contenedores y procesamiento. Estructura simplificada:

```text
ContentInfo
  contentType = id-signedData (1.2.840.113549.1.7.2)
  content [0] EXPLICIT SignedData
    version
    digestAlgorithms SET OF AlgorithmIdentifier
    encapContentInfo
      eContentType (id-data 1.2.840.113549.1.7.1 habitualmente)
      eContent [0] EXPLICIT OCTET STRING OPTIONAL
    certificates [0] IMPLICIT OPTIONAL
    crls [1] IMPLICIT OPTIONAL
    signerInfos SET OF SignerInfo
      version, sid, digestAlgorithm
      signedAttrs [0] IMPLICIT OPTIONAL
      signatureAlgorithm
      signature OCTET STRING
      unsignedAttrs [1] IMPLICIT OPTIONAL
```

En CMS attached/encapsulado eContent incluye los bytes; en detached, eContent ausente y el receptor aporta bytes exactos de contenido. La firma detached no significa firma incompleta: evita duplicar documento grande y permite incrustar CMS independiente en PDF. Si verificas una detached con archivo equivocado, debe fallar aunque su nombre o apariencia coincida. Si es attached, extraer y comparar exactamente payload esperado; no confiar en una copia externa discrepante y no procesar contenido devuelto antes de comprobar validación. La codificación DER tiene tamaños variables; CMS permite otras encodings según estándar y algunos perfiles requieren DER específicos. No tratar estructura como JSON.

## 2. Qué se firma realmente cuando hay signedAttrs

En SignedData con signedAttrs, primero se calcula digest de eContent (octetos de contenido, no tags/length del OCTET STRING). messageDigest atributo firmado contiene ese digest como OCTET STRING; contentType identifica tipo de contenido. Los atributos se codifican DER, con reglas de SET OF sorting, y la entrada de firma para signedAttrs usa encoding DER de SET OF de atributos con tag universal (0x31), no la etiqueta [0] IMPLICIT (0xa0) del campo contextual de SignerInfo. Este detalle de RFC 5652 §5.4 importa en verificación, y la biblioteca lo maneja. La firma cubre atributos, que incluyen hash de contenido; no es equivalente a firmar solo digest desnudo ni a firmar toda la estructura SignedData. El propio certificado en estructura no se firma directamente por estar al lado de la firma. El atributo signingTime es una afirmación temporal del firmante, podría venir de reloj no confiable. No convertirlo en prueba de TSA.

Flujo:
1. Obtener M exacto, digest, atributos y codificar según formato.
2. Firmar DER de atributos mediante algoritmo acordado con privada de hoja.
3. Incluir SignerInfo y certificados de ayuda según perfil. La CA raíz no adquiere confianza al ser embebida.
4. Verificador reconstruye digest contenido, valida atributos esperados y firma, comprueba algoritmo, cadena y políticas.
5. Identificar certificado de firmante y validar que rol/contexto es esperado.

UnsignedAttrs están fuera de firma principal; algunos incorporan un token de TSA que firma el hash de valor de firma. La protección adicional depende de su propio mecanismo y verificación. No interpretar atributo arbitrario sin firma como afirmación autenticada del firmante. Un set de múltiples SignerInfo contiene múltiples firmas independientes; cada política debe decidir cuáles son necesarias, no aceptar «alguna válida» si se requirieron todas.

## 3. ESS, CAdES y perfil

Una firma debe vincular certificado concreto para evitar ambigüedad de sustitución. El atributo signingCertificateV2 descrito en RFC 5035 incluye ESSCertIDv2 con hash de certificado (SHA-256 por defecto en su sintaxis, y posible identificador issuerSerial). Al estar en signedAttrs, la firma protege ese vínculo. No es lo mismo que una etiqueta kid, ni el digest del documento. Una biblioteca puede exigir atributo para determinado perfil; OpenSSL cms -sign -cades produce atributo de vinculación ESS, y -verify -cades lo comprueba junto con firma y validación. El programa cades.py genera CMS detached desde bytes propios, verifica contra ancla y fingerprint del certificado esperado y constata que CMS simple sin ESS no satisface ese requisito. No se certifica conformidad con CAdES-B-B ni un perfil ETSI completo, que tiene requisitos adicionales.

CAdES aplica perfiles al CMS, XAdES al contexto XMLDSig y PAdES al PDF. Son normas técnicas de formato y evidencia, no una equivalencia directa con FEA chilena. El atributo firmado no demuestra voluntad de una persona; es enlace criptográfico a credencial. Una estructura que contiene data y firma correcta puede seguir no siendo adecuada para un proceso que demanda timestamp, autorización, política de conservación o proveedor específico.

## 4. Programas y herramientas

cms.py usa cryptography PKCS7SignatureBuilder, ECDSA y SHA256, opciones Binary (bytes exactos) y DetachedSignature (según prueba). OpenSSL cms -verify -inform DER -binary -CAfile root.pem -no-CApath -no-CAstore -purpose smimesign -signer observed.pem -out out.bin; -content para detached. El wrapper temporal genera root y hoja, compara firma vigente, bytes recuperados y una lista de exactamente un certificado observado, fijado por huella. No se usa -noverify ni -nosigs en decisión de confianza. En la prueba adjunta se exige payload idéntico aun si contenido encapsulado validó. cades.py añade -cades. No hay consultas de revocación ni perfiles de confianza nacionales. En producción se requiere validación de archivo, estado del certificado, fecha y evaluación de estructura y políticas compatibles.

Con 1 MB de PDF, CMS de unos KB y certificados intermedios pueden almacenarse detached o incluidos según perfil y política. Verificar el contenedor no verifica la información que se muestra si un parser interpreta PDF distinto, ni si existe otra revisión posterior no cubierta. Por eso abordamos ByteRange y revisiones separadamente.

**Práctica:** [H](laboratorios/H-cms.md) y [I](laboratorios/I-cades.md). Comprueba contenido adjunto y detached, otra raíz, propósito incorrecto, alteración de datos y vínculo ESS. Explica qué significa cada retorno, no confundas lectura ASN.1 con verificación.

Siguiente: [firma PDF](09-pdf.md).
