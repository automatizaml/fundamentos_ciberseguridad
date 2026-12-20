# Anexo D — Catálogo de comandos Python, OpenSSL y curl

Ejecuta desde la carpeta del módulo. El wrapper genera archivos propios y temporales, utiliza opciones fijas sin destino configurable y comprueba retornos. Los nombres de fichero de OpenSSL viven solo en ese directorio. No ejecutar contra terceros ni desactivar verificación. En versión distinta puede cambiar salida u opciones.

| Comando | Tarea | Evidencia |
|---|---|---|
| `python3 -B codigo/acme_model.py` | Demostración propia: acme_model | Ejecutado, rc 0 |
| `python3 -B codigo/cadena.py` | Demostración propia: cadena | Ejecutado, rc 0 |
| `python3 -B codigo/clienthello.py` | Demostración propia: clienthello | Ejecutado, rc 0 |
| `python3 -B codigo/csr.py` | Demostración propia: csr | Ejecutado, rc 0 |
| `python3 -B codigo/der_tlv.py` | Demostración propia: der_tlv | Ejecutado, rc 0 |
| `python3 -B codigo/https_local.py` | Demostración propia: https_local | Ejecutado, rc 0 |
| `python3 -B codigo/inventario.py` | Demostración propia: inventario | Ejecutado, rc 0 |
| `python3 -B codigo/mtls.py` | Demostración propia: mtls | Ejecutado, rc 0 |
| `python3 -B codigo/nombres.py` | Demostración propia: nombres | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py` | Demostración propia: openssl_lab | Ejecutado, rc 0 |
| `python3 -B codigo/pki.py` | Demostración propia: pki | Ejecutado, rc 0 |
| `python3 -B codigo/revocacion.py` | Demostración propia: revocacion | Ejecutado, rc 0 |
| `python3 -B codigo/sni_alpn.py` | Demostración propia: sni_alpn | Ejecutado, rc 0 |
| `python3 -B codigo/tls_bio.py` | Demostración propia: tls_bio | Ejecutado, rc 0 |
| `python3 -B codigo/tls_records.py` | Demostración propia: tls_records | Ejecutado, rc 0 |
| `python3 -B codigo/tls_schedule.py` | Demostración propia: tls_schedule | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py verify` | Ruta, propósito, nombre y perfil estricto | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py missing-intermediate` | Falla esperada por intermedia ausente | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py wrong-name` | Rechazo nombre ajeno | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py verify-ip` | IP SAN correcta | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py wrong-ip` | IP SAN diferente | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py purpose-client` | Hoja servidor no válida como cliente | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py verify-client` | Hoja cliente correcta | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py crl-revoked` | Rechazo serial revocado | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py crl-clear` | CRL sin serial | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py x509-subject` | Inspección CN | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py x509-issuer` | Inspección emisor | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py x509-dates` | Fechas | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py x509-san` | SAN | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py x509-ku` | KU/EKU | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py x509-bc` | BasicConstraints | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py x509-fingerprint` | Huella SHA256 | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py x509-serial` | Serial | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py x509-checkend` | Vigencia 1 día | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py x509-checkend-late` | Vence antes de 14 días: retorno hijo no cero esperado | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py csr` | Firma CSR | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py crl` | Issuer y fechas CRL | Ejecutado, rc 0 |
| `python3 -B codigo/openssl_lab.py asn1` | ASN.1 parse | Ejecutado, rc 0 |
| `python3 -B codigo/https_local.py python` | HTTPS local, python | Ejecutado, rc 0 |
| `python3 -B codigo/https_local.py curl` | HTTPS local, curl | Ejecutado, rc 0 |
| `python3 -B codigo/https_local.py openssl` | HTTPS local, openssl | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -k Fixtures -v` | Regresión selectiva Fixtures | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -k DER -v` | Regresión selectiva DER | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -k CSR -v` | Regresión selectiva CSR | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -k Chain -v` | Regresión selectiva Chain | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -k Names -v` | Regresión selectiva Names | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -k Revocation -v` | Regresión selectiva Revocation | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -k TLS -v` | Regresión selectiva TLS | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -k Records -v` | Regresión selectiva Records | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -k Schedule -v` | Regresión selectiva Schedule | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -k Mutual -v` | Regresión selectiva Mutual | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -k ACME -v` | Regresión selectiva ACME | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -k Inventory -v` | Regresión selectiva Inventory | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -k Loopback -v` | Regresión selectiva Loopback | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -k CLI -v` | Regresión selectiva CLI | Ejecutado, rc 0 |
| `python3 -B -m unittest discover -s tests -v` | Suite completa | Ejecutado, rc 0 |
| `python3 --version` | Versión Python | Ejecutado, rc 0 |
| `python3 -B -c "import ssl; print(ssl.OPENSSL_VERSION)"` | OpenSSL de Python | Ejecutado, rc 0 |
| `python3 -B -c "import cryptography; print(cryptography.__version__)"` | Versión dependencia | Ejecutado, rc 0 |
| `python3 -B -c "from cryptography.hazmat.backends.openssl import backend; print(backend.openssl_version_text())"` | Versión backend cryptography | Ejecutado, rc 0 |
| `openssl version` | OpenSSL de CLI | Ejecutado, rc 0 |
| `openssl version -a` | Build OpenSSL | Ejecutado, rc 0 |
| `openssl list -digest-algorithms` | Algoritmos disponibles, no todo recomendado | Ejecutado, rc 0 |
| `openssl list -public-key-algorithms` | Tipos clave disponibles | Ejecutado, rc 0 |
| `openssl ciphers -v -s -tls1_3` | Suites TLS 1.3 disponibles | Ejecutado, rc 0 |
| `openssl ciphers -v -s -tls1_2` | Suites TLS 1.2 disponibles; inventario, no activar todas | Ejecutado, rc 0 |
| `openssl verify -help` | Opciones validación | Ejecutado, rc 0 |
| `openssl x509 -help` | Opciones inspección X.509 | Ejecutado, rc 0 |
| `openssl req -help` | Opciones CSR | Ejecutado, rc 0 |
| `openssl crl -help` | Opciones CRL | Ejecutado, rc 0 |
| `openssl s_client -help` | Opciones cliente TLS sin conexión | Ejecutado, rc 0 |
| `openssl asn1parse -help` | Opciones ASN.1 | Ejecutado, rc 0 |
| `curl --version` | Versión de curl | Ejecutado, rc 0 |
| `curl --help tls` | Opciones TLS sin solicitudes | Ejecutado, rc 0 |

**Total: 74 comandos ejecutados**. Un rechazo de OpenSSL está envuelto por un proceso Python que retorna 0 cuando el rechazo coincide con lo previsto; esto no significa que el certificado negativo pase validación.

## Sintaxis OpenSSL que ejecuta internamente el wrapper

Fragmentos de referencia: no son un procedimiento ejecutable independiente, pues los archivos se destruyen al terminar. Para ejecutar, usa el caso correspondiente arriba. Parámetros de confianza explícitos; no usar rutas reales.

| Caso | Opciones verificadas dentro del wrapper | Qué observar |
|---|---|---|
| verify | `verify -CAfile root.pem -no-CApath -no-CAstore -untrusted inter.pem -purpose sslserver -verify_hostname portal.test -x509_strict server.pem` | Cadena y nombre correctos |
| wrong-name | `-verify_hostname other.test` | Firma no basta |
| verify-ip | `-verify_ip 127.0.0.1` | IP-ID |
| purpose-client | `-purpose sslclient` | Separar usos |
| crl-revoked | `-crl_check -CRLfile revoked.pem` | Serial revocado |
| x509-ku | `x509 -in server.pem -noout -ext keyUsage,extendedKeyUsage` | Inspección no valida ruta |
| x509-fingerprint | `x509 -in server.pem -noout -sha256 -fingerprint` | Huella DER |
| csr | `req -in request.pem -noout -verify` | PoP, no permiso de emitir |
| crl | `crl -in revoked.pem -noout -issuer -lastupdate -nextupdate` | Metadatos, no decide política |
| asn1 | `asn1parse -in server.pem -inform PEM -i` | Estructura ASN.1 |

El HTTPS local invoca s_client con -connect 127.0.0.1:puerto_efímero, -servername portal.test, -verify_hostname portal.test, -verify_return_error, -CAfile raíz temporal, -no-CApath, -no-CAstore y -tls1_3. curl usa --disable, --noproxy, --cacert y --resolve según su wrapper. No se cuenta la sintaxis descriptiva otra vez.
