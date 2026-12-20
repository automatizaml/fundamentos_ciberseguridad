"""CSR PKCS#10 y política de emisión explícita, laboratorio de nombre fijo."""
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from pki import key,name,certificate,build,HOST
from cryptography.x509.oid import ExtensionOID

def request(private,dns=HOST,ca_request=False):
    b=x509.CertificateSigningRequestBuilder().subject_name(name('Solicitante de aula')).add_extension(
        x509.SubjectAlternativeName([x509.DNSName(dns)]),critical=False)
    if ca_request:b=b.add_extension(x509.BasicConstraints(ca=True,path_length=0),critical=True)
    return b.sign(private,hashes.SHA256())

def approve(req,lab):
    if not req.is_signature_valid:raise ValueError('firma CSR inválida')
    # No confiar en CN ni copiar extensiones sin política; solo SAN normalizado exacto y PoP.
    if set(e.oid for e in req.extensions)!={ExtensionOID.SUBJECT_ALTERNATIVE_NAME}:
        raise ValueError('extensiones fuera de perfil')
    san=req.extensions.get_extension_for_class(x509.SubjectAlternativeName).value
    if list(san)!=[x509.DNSName(HOST)]:
        raise ValueError('solicitud no autorizada')
    return certificate('Servidor autorizado de aula',lab.intermediate,lab.now,req.public_key(),dns=HOST)

if __name__=='__main__':
    l=build();k=key();r=request(k);c=approve(r,l)
    print('firma CSR:',r.is_signature_valid,'SAN emitida:',c.extensions.get_extension_for_class(x509.SubjectAlternativeName).value)
    try:approve(request(k,ca_request=True),l)
    except ValueError:print('CA solicitada rechazada')
