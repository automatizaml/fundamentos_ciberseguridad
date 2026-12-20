# Anexo B — PKI documental, CMS, PDF y sellado de tiempo

Desde la carpeta del módulo, abre PYTHONPATH=codigo python3 -B. Pega la preparación y ejecuta expresiones (o guárdalas en un script propio con el mismo PYTHONPATH). Cada fila fue evaluada en Linux de referencia. Solo fixtures y vectores públicos; no imprimir privadas ni datos de terceros. Salidas de hashes/curvas/longitudes son evidencia observada, no certificación.

```python
from aula import MENSAJE,flip
from cryptography import x509
from cryptography.x509.oid import ExtendedKeyUsageOID
import pki_firma as pk,cms,cades,pdf_firma as pdf,timestamp as ts
l=pk.build();r=l.root.cert;c=l.signer.cert;t=l.tsa.cert
def ext(c,cls):return c.extensions.get_extension_for_class(cls)

det=cms.sign(l.signer,MENSAJE)
att=cms.sign(l.signer,MENSAJE,False)
cad=cades.sign_der(l,MENSAJE)
pdf1=pdf.build_pdf(l);pdf2=pdf.build_pdf(l,'cades')
buf,br=pdf.template()
```

| Expresión Python | Resultado comprobado | Interpretación |
|---|---|---|
| `r.subject.rfc4514_string()` | `'CN=CA solo laboratorio'` | Sujeto de raíz |
| `r.issuer.rfc4514_string()` | `'CN=CA solo laboratorio'` | Emisor de raíz |
| `r.version.name` | `'v3'` | Versión de raíz |
| `r.signature_hash_algorithm.name` | `'sha256'` | Hash de certificado raíz |
| `ext(r,x509.BasicConstraints).value.ca` | `True` | CA según rol |
| `ext(r,x509.BasicConstraints).value.path_length` | `0` | Profundidad máxima |
| `ext(r,x509.KeyUsage).value.key_cert_sign` | `True` | Firma de certificados |
| `ext(r,x509.KeyUsage).value.digital_signature` | `False` | Firma digital KU |
| `ext(r,x509.KeyUsage).value.content_commitment` | `False` | KU no equivale a calificación jurídica |
| `len(pk.fingerprint(r))` | `64` | Huella SHA256 hexadecimal |
| `r.not_valid_before_utc<r.not_valid_after_utc` | `True` | Ventana temporal |
| `c.subject.rfc4514_string()` | `'CN=Firmante sintetico A'` | Sujeto de firmante |
| `c.issuer.rfc4514_string()` | `'CN=CA solo laboratorio'` | Emisor de firmante |
| `c.version.name` | `'v3'` | Versión de firmante |
| `c.signature_hash_algorithm.name` | `'sha256'` | Hash de certificado firmante |
| `ext(c,x509.BasicConstraints).value.ca` | `False` | CA según rol |
| `ext(c,x509.BasicConstraints).value.path_length` | `None` | Profundidad máxima |
| `ext(c,x509.KeyUsage).value.key_cert_sign` | `False` | Firma de certificados |
| `ext(c,x509.KeyUsage).value.digital_signature` | `True` | Firma digital KU |
| `ext(c,x509.KeyUsage).value.content_commitment` | `True` | KU no equivale a calificación jurídica |
| `len(pk.fingerprint(c))` | `64` | Huella SHA256 hexadecimal |
| `c.not_valid_before_utc<c.not_valid_after_utc` | `True` | Ventana temporal |
| `t.subject.rfc4514_string()` | `'CN=TSA sintetica'` | Sujeto de TSA |
| `t.issuer.rfc4514_string()` | `'CN=CA solo laboratorio'` | Emisor de TSA |
| `t.version.name` | `'v3'` | Versión de TSA |
| `t.signature_hash_algorithm.name` | `'sha256'` | Hash de certificado TSA |
| `ext(t,x509.BasicConstraints).value.ca` | `False` | CA según rol |
| `ext(t,x509.BasicConstraints).value.path_length` | `None` | Profundidad máxima |
| `ext(t,x509.KeyUsage).value.key_cert_sign` | `False` | Firma de certificados |
| `ext(t,x509.KeyUsage).value.digital_signature` | `True` | Firma digital KU |
| `ext(t,x509.KeyUsage).value.content_commitment` | `True` | KU no equivale a calificación jurídica |
| `len(pk.fingerprint(t))` | `64` | Huella SHA256 hexadecimal |
| `t.not_valid_before_utc<t.not_valid_after_utc` | `True` | Ventana temporal |
| `c.verify_directly_issued_by(r) is None` | `True` | Firma directa hoja, no política |
| `t.verify_directly_issued_by(r) is None` | `True` | Firma directa TSA |
| `pk.fingerprint(c)!=pk.fingerprint(t)` | `True` | Identidades distintas |
| `ExtendedKeyUsageOID.EMAIL_PROTECTION in ext(c,x509.ExtendedKeyUsage).value` | `True` | Propósito CMS aula |
| `list(ext(t,x509.ExtendedKeyUsage).value)==[ExtendedKeyUsageOID.TIME_STAMPING]` | `True` | TSA dedicada |
| `ext(t,x509.ExtendedKeyUsage).critical` | `True` | Crítica según RFC 3161 |
| `cms.verify(r,c,det,MENSAJE)` | `True` | CMS detached |
| `cms.verify(r,c,det,flip(MENSAJE))` | `False` | Documento cambiado |
| `cms.verify(r,t,det,MENSAJE)` | `False` | Pin incorrecto |
| `cms.verify(pk.build().root.cert,c,det,MENSAJE)` | `False` | Otra CA |
| `cms.verify(r,c,flip(det),MENSAJE)` | `False` | DER manipulado |
| `cms.verify(r,c,att,MENSAJE,False)` | `True` | Contenido encapsulado |
| `cms.verify(r,c,att,b"otro",False)` | `False` | Contenido esperado no coincide |
| `cms.verify(r,t,cms.sign(l.tsa,MENSAJE),MENSAJE)` | `False` | Cert de propósito equivocado |
| `cades.verify_der(l,MENSAJE,cad)` | `True` | ESS en signedAttrs |
| `cades.verify_der(l,flip(MENSAJE),cad)` | `False` | Digest cambiado |
| `cades.verify_der(l,MENSAJE,flip(cad))` | `False` | Firma/DER cambiado |
| `cades.verify_der(l,MENSAJE,det)` | `False` | CMS sin ESS |
| `cades.verify_der(pk.build(),MENSAJE,cad)` | `False` | Otra raíz o certificado |
| `br` | `(0, 628, 17014, 350)` | ByteRange fixture CMS |
| `len(buf)` | `17364` | Longitud total |
| `br[2]-br[1]` | `16386` | Gap Contents con delimitadores |
| `len(pdf.ranges(buf,br))` | `978` | Bytes cubiertos |
| `len(pdf1)==len(buf)` | `True` | Sin desplazamiento de offsets |
| `pdf.check(l,pdf1)` | `True` | PDF CMS válido en perfil fijo |
| `pdf.check(l,pdf2,"cades")` | `True` | PDF con ESS válido en perfil fijo |
| `pdf.check(l,pdf2,"cms")` | `False` | Perfil SubFilter incorrecto |
| `pdf.check(l,pdf1+b"\n")` | `False` | Revisión adicional no admitida |
| `pdf.check(l,pdf1.replace(b"Acta sintetica",b"Acta modificad",1))` | `False` | Contenido cambiado |
| `pdf.check(pk.build(),pdf1)` | `False` | PDF validado con raíz ajena |
| `pdf.check(l,pdf1[:-1])` | `False` | Truncamiento |
| `pdf.ranges(buf,(1,2,3,4))` | `ValueError (rechazo)` | No empieza en 0 |
| `pdf.ranges(buf,(0,br[1],br[2],br[3]-1))` | `ValueError (rechazo)` | Cobertura incompleta |
| `pdf.der_size(bytes.fromhex("3000"))` | `2` | SEQUENCE mínima (no CMS válido) |
| `pdf.der_size(bytes.fromhex("308101"))` | `ValueError (rechazo)` | Longitud DER no mínima |
| `ts.demo()` | `(True, True, False, False, False)` | Consulta, datos, cambio, nonce, raíz |
| `pdf.poppler_math(pdf1)` | `True` | Solo matemática en Poppler, no confianza |
| `pdf.poppler_math(pdf2)` | `True` | Solo matemática perfil con ESS |

**Total: 71 expresiones evaluadas.** Los rechazos forman parte de la evidencia. No alteres validaciones para evitar excepciones.
