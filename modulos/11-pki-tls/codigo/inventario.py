"""Metadatos de certificados propios; ventana de renovación y comprobación de par."""
from cryptography import x509
from cryptography.hazmat.primitives import hashes,serialization
from datetime import timedelta
from pki import build

def spki(public):return public.public_bytes(serialization.Encoding.DER,serialization.PublicFormat.SubjectPublicKeyInfo)
def same_key(cert,private):return spki(cert.public_key())==spki(private.public_key())
def classify(cert,now,warning_days=14):
    if type(warning_days) is not int or not 0<=warning_days<=365:raise ValueError('umbral')
    if now<cert.not_valid_before_utc:return 'aun no valido'
    if now>=cert.not_valid_after_utc:return 'vencido'
    if cert.not_valid_after_utc-now<=timedelta(days=warning_days):return 'renovar'
    return 'vigente'
def inventory(cert,now):
    return {'subject':cert.subject.rfc4514_string(),'issuer':cert.issuer.rfc4514_string(),
            'not_after':cert.not_valid_after_utc.isoformat(),'fingerprint_sha256':cert.fingerprint(hashes.SHA256()).hex(),
            'status':classify(cert,now)}
if __name__=='__main__':
    l=build();print('estado:',classify(l.server.cert,l.now),'par correcto:',same_key(l.server.cert,l.server.private))
    print('raíz a 14 días:',classify(l.root.cert,l.now))
