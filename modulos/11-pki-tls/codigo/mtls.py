"""mTLS local y autorización posterior a validación criptográfica."""
from cryptography import x509
from pki import build,files,CLIENT_URI,issue
from tls_bio import contexts,connect,exchange

def authorize(cert,tenant,operation):
    # SOLO invocar tras handshake CERT_REQUIRED con CA y perfil de cliente.
    # No aceptar una cert aportada por HTTP como evidencia de handshake.
    if tenant!='A' or operation not in ('read','status'):return False
    try:
        san=cert.extensions.get_extension_for_class(x509.SubjectAlternativeName).value
        return san.get_values_for_type(x509.UniformResourceIdentifier)==[CLIENT_URI]
    except x509.ExtensionNotFound:return False

def run(tenant='A',operation='read',client_identity=CLIENT_URI):
    l=build()
    identity=issue('Cliente de aula',l.intermediate,l.now,uri=client_identity,client=True)
    with files(l,client=identity) as p:
        c,s,_,_=connect(*contexts(p,'mutual'))
        cert=x509.load_der_x509_certificate(s.sslobj.getpeercert(binary_form=True))
        return authorize(cert,tenant,operation)

if __name__=='__main__':
    print('A read',run(),'B read',run('B'),'A delete',run('A','delete'))
