# 07. Certificados de firma digital y vínculo de identidad

**Objetivo:** distinguir credencial de firma documental, autenticación TLS y autoridad de sellado de tiempo; diseñar política de verificación con CA, identidad y propósito. RFC 5280 y RFC 3161 (R151/R175).

## 1. Certificado no es firma del documento

X.509 certifica un vínculo entre una pública y datos de identidad/política. La CA firma TBSCertificate, no cada documento producido posteriormente. El firmante usa privada de hoja para firmar datos, y el verificador usa pública de hoja para verificar. La CA no necesita la privada del usuario para emitir el certificado a partir de CSR. Su propia clave de CA no debe actuar como firmante de todos los documentos. Un certificado TLS para portal.test puede autenticar al servidor; no acredita necesariamente identidad de persona ni permite firma documental conforme a política.

El módulo 11 construyó ruta de servidor con SAN DNS; para firma, el propósito es distinto y puede exigir políticas OID, atributos de sujeto, usos de clave, perfil de identidad, validación de rol, sello de tiempo y confianza en proveedor. No importar de forma ciega las anclas de navegador para evaluar firmas electrónicas. Una raíz autofirmada propia no es acreditación. La validación de ruta depende de anclas conocidas, evidencia de estado y fecha de validación, y el uso permitido en la hoja. Un certificado cuyo CN coincide con usuario puede no ser confiable. Un certificado válido puede acreditar identidad pero no poder de representación.

## 2. Tres roles del laboratorio

```mermaid
flowchart TD
 R["Ancla CA de aula, clave en memoria"] --> S["Hoja firmante, digitalSignature, EKU emailProtection"]
 R --> T["Hoja TSA, EKU timeStamping crítica"]
 S --> C["CMS / PDF firmado"]
 T --> X["Respuesta RFC 3161"]
 C --> V["Verificador con ancla y perfil propios"]
 X --> V
```

pki_firma.py construye raíz autofirmada con BasicConstraints CA=true, pathLen=0, keyCertSign/crlSign. Emite dos hojas EC P-256, certificados separados con issuer de CA y SKI/AKI. Firmante tiene KU digitalSignature/contentCommitment y EKU emailProtection para compatibilidad con prueba CMS OpenSSL propósito smimesign. Esto no representa perfil nacional de firma documental ni prueba CAdES/PAdES conforme por sí solo. TSA tiene EKU timeStamping crítica y única según perfil RFC 3161; la privada se distingue de firmante. El uso de un mismo emisor de aula simplifica laboratorio; una TSA productiva tiene política, custodia y requisitos operacionales propios. Las CA no deben certificar otra identidad sin autenticación/autoridad correspondiente. 
El script no publica certificados utilizables ni instala raíces. Las claves raíz quedan en memoria, hojas se exportan solo en temporal POSIX con permisos restrictivos según operación CLI. No hay garantía de borrado forense. La pública de certificado y fingerprint no son privada; aun metadatos de certificados reales pueden ser información identificable, evita compartir sin necesidad.

## 3. Validación de firmante

Un CMS SignedData puede transportar certificados; escoger el primero de la lista es incorrecto. SignerInfo referencia emisor+serial o subjectKeyIdentifier; el verificador encuentra certificado y comprueba firma. El orden de certificados incrustados no establece confianza. La verificación real de CMS en aula usa OpenSSL, CAfile explícito, sin CApath/CAstore por defecto, propósito smimesign y salida -signer para identificar el certificado realmente usado; compara su huella SHA-256 (DER) con la esperada. Rechaza firma de otro certificado aunque se hubiera emitido bajo la raíz o aunque los bytes del mensaje fuesen iguales. Pin fijo de certificado es política deliberada de este ejercicio; en sistemas con renovación hay que permitir claves/certificados autorizados por intervalo y conservar versiones de confianza históricas. Pin de SPKI es diferente de pin de certificado.

La política debe distinguir resultado criptográfico, cadena, KU/EKU, identidad, acreditación y autorización. KU contentCommitment es bit de extensión, no prueba jurídica automática ni consentimiento humano. La existencia de certificado TSA con timeStamping no valida reloj de tercero por sí sola. El tiempo de la TSA está vinculado a política y fuente de tiempo confiables. 
Una vulnerabilidad de diseño es tratar «certificado emitido en algún momento» como «válido ahora» o «válido al firmar». Expiración no equivale a revocación; evidencia histórica y política son necesarias. El módulo 11 enseñó CRL/OCSP; aplicaremos ventanas y tiempo de referencia a firma documental en lección 12.

## 4. Gestión de claves

Asignar identificadores de clave, fechas, propósito y custodio; separar clave de CMS del sello de auditoría, clave TLS y TSA. Mantener material privado no exportable donde sea adecuado, controlar autorización de uso (autenticación en cada acto/ventana, límites, segregación), rotación y revocación, auditoría de acceso y de uso de API. Cifrar un PKCS#12 almacenado no basta si el proceso puede exportarlo o tiene contraseña en archivo .env. El módulo no implementa custodio remoto, acreditación ni PKCS#11 real. El diseño debe documentar responsabilidad entre proveedor de firma, SaaS y usuario.

**Práctica:** [G](laboratorios/G-pki.md). Compara EKU y restricciones de las tres credenciales; verifica firma de CA directa y explica qué no comprueba. Intenta verificar el CMS de hoja TSA usando propósito de firmante; debe rechazarse. No instales raíz local de aula.

Siguiente: [CMS y CAdES](08-cms-cades.md).
