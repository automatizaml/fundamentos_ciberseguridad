# Glosario de PKI y TLS

| Término | Significado |
|---|---|
| PKI | Infraestructura de claves públicas: emisión, identidades, confianza y ciclo de vida. |
| CA / RA | Autoridad de certificación / función de registro y autorización de identidad. |
| Ancla | Clave o certificado reconocido previamente por política local. |
| Ruta / cadena | Secuencia de certificados hacia un ancla. Construir no equivale a validar. |
| X.509 | Modelo de certificados y listas de revocación con campos y extensiones. |
| ASN.1 / DER | Notación de tipos y reglas de codificación distinguida binaria. |
| TLV | Tag, longitud, valor. |
| PEM | Representación textual base64 con límites de etiqueta. |
| TBSCertificate | Bytes del cuerpo de certificado sobre los que se firma. |
| OID | Identificador de objetos, algoritmos y extensiones. |
| SPKI | SubjectPublicKeyInfo, formato de clave pública y algoritmo. |
| Serial | Identificador del certificado dentro del ámbito del emisor. |
| SAN | Subject Alternative Name, identidades tipadas. |
| CN | Common Name de sujeto; no usar como sustituto de SAN de servicio moderno. |
| BasicConstraints / pathLen | Define capacidad CA y restricción de profundidad CA. |
| KU / EKU | Key Usage y Extended Key Usage: capacidad criptográfica y propósito. |
| SKI / AKI | Identificadores de clave de sujeto y autoridad (ayudan a seleccionar). |
| NameConstraints | Restricciones de nombres durante validación de rutas. |
| CSR / PKCS#10 | Solicitud firmada de certificado. |
| PoP | Prueba de posesión de la clave privada correspondiente. |
| CRL / DP | Lista firmada de revocación / puntos de distribución. |
| OCSP / CertID | Protocolo de estado y referencia al certificado consultado. |
| Stapling | Transporte de respuesta OCSP por servidor en TLS. |
| ACME / ARI | Protocolo de gestión automatizada / información de renovación. |
| JWS / JWK | Firma y representación de clave JSON utilizadas en ACME. |
| CAA / CT | Política DNS de autorización a CA / transparencia de certificados. |
| TLS | Protocolo seguro de transporte; no sustituye seguridad de aplicación. |
| Registro | Unidad de framing/protección TLS. |
| AEAD / AAD | Cifrado autenticado con datos adicionales autenticados. |
| ECDHE | Acuerdo efímero Diffie-Hellman sobre curvas elípticas. |
| Forward secrecy | Protección de secretos antiguos ante posterior compromiso de claves de largo plazo, bajo condiciones. |
| Suite | Combinación de AEAD/hash en TLS 1.3; en versiones anteriores incluye más decisiones. |
| Transcript | Concatenación de mensajes de handshake según reglas del protocolo. |
| CertificateVerify | Firma de prueba de posesión y vinculación al transcript de TLS. |
| Finished | Confirmación autenticada del transcript y secreto derivado. |
| HKDF | Derivación Extract-and-Expand mediante HMAC. |
| Traffic secret | Secreto derivado para una fase y dirección. |
| Nonce | Entrada de AEAD que no se debe repetir bajo la misma clave. |
| PSK / 0-RTT | Clave precompartida / early data, con consideraciones especiales de replay. |
| SNI | Nombre de servidor solicitado durante handshake. |
| ALPN | Negociación del protocolo de aplicación. |
| mTLS | Autenticación mutua criptográfica en TLS. |
| Terminación TLS | Endpoint en el que se descifra el enlace; otro enlace requiere controles propios. |
| RLS | Seguridad por fila en base de datos, independiente de TLS. |
