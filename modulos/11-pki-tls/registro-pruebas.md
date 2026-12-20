# Registro de pruebas — módulo 11

**Fecha:** 20-12-2026. Linux x86_64, Python 3.12.16, cryptography 50.0.0 (backend OpenSSL 4.0.1), ssl de Python y CLI OpenSSL 3.5.10, curl 8.14.1 con OpenSSL. Dependencia ya disponible; instalación en venv no ensayada. No se comprobó macOS/Windows ni producción.

```text
python3 -B -m unittest discover -s tests -q
Ran 127 tests
OK
```

| Grupo | Pruebas |
|---|---:|
| Fixtures (PKI, firma, SAN, archivos temporales) | 13 |
| DER | 9 |
| CSR | 6 |
| Chain | 13 |
| Names | 12 |
| Revocation | 10 |
| TLS | 11 |
| Records y ClientHello | 8 |
| Schedule (RFC 8448) | 11 |
| Mutual (mTLS, SNI, ALPN) | 10 |
| ACME | 6 |
| Inventory | 7 |
| Loopback | 3 |
| CLI | 8 |
| **Total** | **127** |

Sin tests omitidos en el entorno de referencia. Ejecutados individualmente los 16 programas, los bloques de los 16 laboratorios, 22 casos OpenSSL fijos, 248 expresiones y 74 comandos del catálogo (estos indicadores se solapan; no sumarlos como pruebas independientes). El certificado correcto dio ruta de 3 elementos; nombre, IP, emisor/raíz, vencimiento, extensión crítica desconocida, constraint y uso incompatibles produjeron rechazos. La comprobación CRL/OCSP es de perfil acotado, no implementación completa de RFC 5280/6960. La validación de cadena usa biblioteca; no verifica revocación online. Python/curl contra HTTPS propio obtuvieron respuesta; OpenSSL s_client confirmó handshake y validación, sin enviar HTTP. Suite local TLS 1.3 observada TLS_AES_256_GCM_SHA384; TLS 1.2 ECDHE-ECDSA-AES256-GCM-SHA384. ALPN h2 en algunos handshakes no implica implementación HTTP/2.

## Límites y decisiones

No hubo conexión externa, instalación de CA, cambios de DNS, firewall o proxy, emisión en CA pública, captura de tráfico, exportación de secretos, reanudación o 0-RTT real, prueba de Nginx, ECH, OCSP online, HSM, gestión de claves productivas, RLS, evaluación de conformidad ni canales laterales. ACME simulado, comparador de nombres limitado, parser TLV/record/ClientHello superficial y vector HKDF público. Las claves de hoja temporales se eliminan al cerrar contexto; no hay garantía de borrado forense. Los resultados no son certificación de seguridad. 
