# Anexo A — X.509, DER, CSR y validación

Ejecuta desde la carpeta del módulo: PYTHONPATH=codigo python3 -B. Primero pega la preparación; luego ejecuta las expresiones individualmente. Todas fueron evaluadas en el entorno de referencia. Los booleanos y excepciones son observaciones, no prueba de seguridad universal. Datos propios de aula; no imprime privadas.

```python
import pki as p, der_tlv as d, csr, cadena as ch, nombres as n
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.x509.oid import ExtendedKeyUsageOID
from datetime import timedelta
l=p.build(); c=l.server.cert; i=l.intermediate.cert
root=l.root.cert; cli=l.client.cert; k=p.key()
def ext(cert,cls): return cert.extensions.get_extension_for_class(cls).value


```

| Expresión Python | Salida observada | Interpretación |
|---|---|---|
| `root.subject.rfc4514_string()` | `'CN=CA raiz de aula'` | Sujeto público de ancla |
| `root.issuer.rfc4514_string()` | `'CN=CA raiz de aula'` | Emisor de ancla |
| `root.version.name` | `'v3'` | Versión X.509 de ancla |
| `root.signature_hash_algorithm.name` | `'sha256'` | Hash de firma de ancla |
| `root.public_key().curve.name` | `'secp256r1'` | Curva de clave de ancla |
| `0 < root.serial_number < 2**159` | `True` | Serial positivo de ancla |
| `root.not_valid_before_utc < l.now < root.not_valid_after_utc` | `True` | Ventana vigente de ancla |
| `ext(root,x509.BasicConstraints).ca` | `True` | Capacidad CA de ancla |
| `ext(root,x509.BasicConstraints).path_length` | `1` | Restricción pathLen de ancla |
| `ext(root,x509.KeyUsage).digital_signature` | `False` | Firma digital permitida de ancla |
| `ext(root,x509.KeyUsage).key_cert_sign` | `True` | Firma certificados de ancla |
| `ext(root,x509.KeyUsage).crl_sign` | `True` | Firma CRL de ancla |
| `len(root.fingerprint(hashes.SHA256()))` | `32` | Huella DER en bytes de ancla |
| `root==x509.load_der_x509_certificate(p.der(root))` | `True` | Roundtrip DER de ancla |
| `root==x509.load_pem_x509_certificate(p.pem(root))` | `True` | Roundtrip PEM de ancla |
| `i.subject.rfc4514_string()` | `'CN=CA emisora de aula'` | Sujeto público de emisor |
| `i.issuer.rfc4514_string()` | `'CN=CA raiz de aula'` | Emisor de emisor |
| `i.version.name` | `'v3'` | Versión X.509 de emisor |
| `i.signature_hash_algorithm.name` | `'sha256'` | Hash de firma de emisor |
| `i.public_key().curve.name` | `'secp256r1'` | Curva de clave de emisor |
| `0 < i.serial_number < 2**159` | `True` | Serial positivo de emisor |
| `i.not_valid_before_utc < l.now < i.not_valid_after_utc` | `True` | Ventana vigente de emisor |
| `ext(i,x509.BasicConstraints).ca` | `True` | Capacidad CA de emisor |
| `ext(i,x509.BasicConstraints).path_length` | `0` | Restricción pathLen de emisor |
| `ext(i,x509.KeyUsage).digital_signature` | `False` | Firma digital permitida de emisor |
| `ext(i,x509.KeyUsage).key_cert_sign` | `True` | Firma certificados de emisor |
| `ext(i,x509.KeyUsage).crl_sign` | `True` | Firma CRL de emisor |
| `len(i.fingerprint(hashes.SHA256()))` | `32` | Huella DER en bytes de emisor |
| `i==x509.load_der_x509_certificate(p.der(i))` | `True` | Roundtrip DER de emisor |
| `i==x509.load_pem_x509_certificate(p.pem(i))` | `True` | Roundtrip PEM de emisor |
| `c.subject.rfc4514_string()` | `'CN=CN no usado como identidad'` | Sujeto público de servidor |
| `c.issuer.rfc4514_string()` | `'CN=CA emisora de aula'` | Emisor de servidor |
| `c.version.name` | `'v3'` | Versión X.509 de servidor |
| `c.signature_hash_algorithm.name` | `'sha256'` | Hash de firma de servidor |
| `c.public_key().curve.name` | `'secp256r1'` | Curva de clave de servidor |
| `0 < c.serial_number < 2**159` | `True` | Serial positivo de servidor |
| `c.not_valid_before_utc < l.now < c.not_valid_after_utc` | `True` | Ventana vigente de servidor |
| `ext(c,x509.BasicConstraints).ca` | `False` | Capacidad CA de servidor |
| `ext(c,x509.BasicConstraints).path_length` | `None` | Restricción pathLen de servidor |
| `ext(c,x509.KeyUsage).digital_signature` | `True` | Firma digital permitida de servidor |
| `ext(c,x509.KeyUsage).key_cert_sign` | `False` | Firma certificados de servidor |
| `ext(c,x509.KeyUsage).crl_sign` | `False` | Firma CRL de servidor |
| `len(c.fingerprint(hashes.SHA256()))` | `32` | Huella DER en bytes de servidor |
| `c==x509.load_der_x509_certificate(p.der(c))` | `True` | Roundtrip DER de servidor |
| `c==x509.load_pem_x509_certificate(p.pem(c))` | `True` | Roundtrip PEM de servidor |
| `cli.subject.rfc4514_string()` | `'CN=Cliente aula A'` | Sujeto público de cliente |
| `cli.issuer.rfc4514_string()` | `'CN=CA emisora de aula'` | Emisor de cliente |
| `cli.version.name` | `'v3'` | Versión X.509 de cliente |
| `cli.signature_hash_algorithm.name` | `'sha256'` | Hash de firma de cliente |
| `cli.public_key().curve.name` | `'secp256r1'` | Curva de clave de cliente |
| `0 < cli.serial_number < 2**159` | `True` | Serial positivo de cliente |
| `cli.not_valid_before_utc < l.now < cli.not_valid_after_utc` | `True` | Ventana vigente de cliente |
| `ext(cli,x509.BasicConstraints).ca` | `False` | Capacidad CA de cliente |
| `ext(cli,x509.BasicConstraints).path_length` | `None` | Restricción pathLen de cliente |
| `ext(cli,x509.KeyUsage).digital_signature` | `True` | Firma digital permitida de cliente |
| `ext(cli,x509.KeyUsage).key_cert_sign` | `False` | Firma certificados de cliente |
| `ext(cli,x509.KeyUsage).crl_sign` | `False` | Firma CRL de cliente |
| `len(cli.fingerprint(hashes.SHA256()))` | `32` | Huella DER en bytes de cliente |
| `cli==x509.load_der_x509_certificate(p.der(cli))` | `True` | Roundtrip DER de cliente |
| `cli==x509.load_pem_x509_certificate(p.pem(cli))` | `True` | Roundtrip PEM de cliente |
| `root.subject==root.issuer` | `True` | Autoemitido no equivale a anclaje |
| `c.issuer==i.subject` | `True` | Nombre emisor candidato |
| `ext(c,x509.AuthorityKeyIdentifier).key_identifier==ext(i,x509.SubjectKeyIdentifier).digest` | `True` | Selección AKI/SKI |
| `ext(i,x509.AuthorityKeyIdentifier).key_identifier==ext(root,x509.SubjectKeyIdentifier).digest` | `True` | Selección para intermedia |
| `c.verify_directly_issued_by(i) is None` | `True` | Firma directa válida |
| `i.verify_directly_issued_by(root) is None` | `True` | Firma intermedia válida |
| `ext(c,x509.SubjectAlternativeName).get_values_for_type(x509.DNSName)` | `['portal.test']` | Identidad DNS |
| `str(ext(c,x509.SubjectAlternativeName).get_values_for_type(x509.IPAddress)[0])` | `'127.0.0.1'` | Identidad IP |
| `ext(cli,x509.SubjectAlternativeName).get_values_for_type(x509.UniformResourceIdentifier)` | `['spiffe://curso.test/tenant/A/service/api']` | Identidad cliente |
| `ExtendedKeyUsageOID.SERVER_AUTH in ext(c,x509.ExtendedKeyUsage)` | `True` | EKU servidor |
| `ExtendedKeyUsageOID.CLIENT_AUTH in ext(cli,x509.ExtendedKeyUsage)` | `True` | EKU cliente |
| `ExtendedKeyUsageOID.CLIENT_AUTH in ext(c,x509.ExtendedKeyUsage)` | `False` | Separación de roles |
| `len(d.certificate_shape(p.der(c)))` | `3` | Tres partes externas |
| `tuple(x[0] for x in d.certificate_shape(p.der(c)))` | `(48, 48, 3)` | Tags de certificado |
| `d.read(bytes.fromhex("02017f")).tag` | `2` | INTEGER tag |
| `d.read(bytes.fromhex("02017f")).end` | `3` | Límite exacto |
| `d.read(bytes.fromhex("0400")).start` | `2` | OCTET STRING vacío |
| `d.read(bytes.fromhex("048180")+bytes(128)).header` | `3` | Longitud DER larga |
| `d.read(bytes.fromhex("0480"))` | `ValueError (rechazo)` | Indefinida rechazada |
| `d.read(bytes.fromhex("04810100"))` | `ValueError (rechazo)` | No mínima rechazada |
| `d.read(bytes.fromhex("020201"))` | `ValueError (rechazo)` | Truncada rechazada |
| `csr.request(k).is_signature_valid` | `True` | Prueba posesión |
| `csr.approve(csr.request(k),l).public_key().public_numbers()==k.public_key().public_numbers()` | `True` | CA conserva pública |
| `csr.approve(csr.request(k,"otro.test"),l)` | `ValueError (rechazo)` | SAN fuera de política |
| `csr.approve(csr.request(k,ca_request=True),l)` | `ValueError (rechazo)` | CA fuera de perfil |
| `ch.check(c,[i],[root],l.now)` | `3` | Ruta y nombre correctos |
| `ch.check(c,[],[root],l.now)` | `0` | Intermedia faltante |
| `ch.check(c,[i],[p.build().root.cert],l.now)` | `0` | Raíz ajena |
| `ch.check(c,[i],[root],l.now,"api.test")` | `0` | Nombre ajeno |
| `ch.check(c,[i],[root],l.now+timedelta(days=8))` | `0` | Vencimiento |
| `ch.check(c,[i],[root],l.now-timedelta(days=2))` | `0` | Todavía inválido |
| `ch.check(c,[i],[root],l.now,"127.0.0.1")` | `3` | Identidad IP |
| `ch.check(c,[i],[root],l.now,"127.0.0.2")` | `0` | IP distinta |
| `n.dns_match('portal.test','portal.test')` | `True` | Comparación DNS limitada |
| `n.dns_match('PORTAL.TEST','portal.test')` | `True` | Comparación DNS limitada |
| `n.dns_match('api.test','portal.test')` | `False` | Comparación DNS limitada |
| `n.dns_match('a.portal.test','*.portal.test')` | `True` | Comparación DNS limitada |
| `n.dns_match('a.b.portal.test','*.portal.test')` | `False` | Comparación DNS limitada |
| `n.dns_match('portal.test','*.portal.test')` | `False` | Comparación DNS limitada |
| `n.dns_match('ap.portal.test','a*.portal.test')` | `False` | Comparación DNS limitada |
| `n.dns_match('badportal.test','*.portal.test')` | `False` | Comparación DNS limitada |
| `n.dns_match('127.0.0.1','127.0.0.1')` | `False` | Comparación DNS limitada |
| `n.dns_match('café.test','café.test')` | `False` | Comparación DNS limitada |
| `n.dns_match('-a.test','-a.test')` | `False` | Comparación DNS limitada |
| `n.dns_match('a..test','a..test')` | `False` | Comparación DNS limitada |
| `n.ip_match('127.0.0.1','127.0.0.1')` | `True` | IP compara valor binario, no DNS |
| `n.ip_match('127.0.0.1','127.0.0.2')` | `False` | IP compara valor binario, no DNS |
| `n.ip_match('::1','0:0:0:0:0:0:0:1')` | `True` | IP compara valor binario, no DNS |
| `n.ip_match('::1','127.0.0.1')` | `False` | IP compara valor binario, no DNS |
| `n.ip_match('portal.test','portal.test')` | `False` | IP compara valor binario, no DNS |

**Total: 110 expresiones evaluadas.** Las excepciones esperadas se documentan como rechazo; no modifiques verificadores para evitarlas.
