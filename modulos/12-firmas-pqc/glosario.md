# Glosario

[Volver al módulo](README.md).

| Término | Definición |
|---|---|
| AEAD | Cifrado autenticado con datos asociados; no sustituye firma pública. |
| Algoritmo fijado | Perfil elegido por política local, no por entrada no autenticada. |
| Ancla | Clave/certificado confiado explícitamente por el verificador. |
| ASN.1/DER | Esquema de tipos y codificación binaria determinista. |
| ByteRange | Lista de desplazamientos y longitudes cubierta por firma PDF. |
| CAdES | Perfil de firma avanzada basado en CMS; ESS por sí solo no lo demuestra. |
| Canonización | Representación de bytes fijada por reglas públicas y versionadas. |
| Checkpoint | Compromiso con raíz, cantidad, contexto y política. |
| CMS | Contenedor Cryptographic Message Syntax. |
| Criptoagilidad | Capacidad inventariada y controlada de cambiar primitivas y perfiles. |
| CRL/OCSP | Fuentes de estado de revocación, con su propia vigencia y confianza. |
| DSS | Estructura PDF para datos de validación; no basta su mera presencia. |
| ECDSA | Firma con curvas elípticas y escalares r,s. |
| Ed25519 | Variante EdDSA sobre Edwards25519. |
| EMSA-PSS | Codificación probabilística de mensaje previa a operación RSA. |
| ESSCertIDv2 | Identificador de certificado mediante digest y campos opcionales. |
| FEA | Firma electrónica avanzada en contexto jurídico chileno; no sinónimo de RSA. |
| Firma desprendida | Firma que requiere contenido externo exacto. |
| HNDL | Recolectar ciphertext hoy para descifrarlo en el futuro. |
| Idempotencia | Repetir una operación equivalente conserva su efecto lógico. |
| JCS | JSON Canonicalization Scheme RFC 8785. |
| JWS | JSON Web Signature; no implica autenticación de sesión ni cifrado. |
| KEM | Mecanismo de encapsulación de clave; no firma. |
| LTA | Perfil de preservación con evidencia temporal renovada. |
| Merkle | Árbol hash que permite pruebas de inclusión. |
| ML-KEM | KEM de retículos modulares, FIPS 203. |
| ML-DSA | Firma de retículos modulares, FIPS 204. |
| Nonce TSP | Vincula respuesta de timestamp con solicitud. |
| PAdES | Perfiles ETSI de firma digital PDF. |
| PQC | Criptografía de clave pública diseñada ante adversarios cuánticos. |
| Rechazo implícito | Decapsulación que retorna material pseudorrandom ante ciphertext inválido de longitud correcta. |
| Revisión incremental | Bytes nuevos añadidos a PDF con nueva vista lógica. |
| SLH-DSA | Firma hash-based sin estado, FIPS 205. |
| TSA | Autoridad de sellado de tiempo. |
| TST | Token de tiempo firmado conforme RFC 3161. |
| Validación histórica | Evaluar la firma con política y evidencia fiable del momento pertinente. |
| Zeroization | Eliminación controlada de material sensible de memoria; no garantizada por Python. |
