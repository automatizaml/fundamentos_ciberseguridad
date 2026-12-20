"""CRL y OCSP firmados por emisor propio en memoria; política didáctica cerrada."""
from cryptography import x509
from cryptography.x509 import ocsp
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.exceptions import InvalidSignature
from datetime import timedelta
from pki import build

def crl(lab,revoked=(),stale=False):
    now=lab.now;issuer=lab.intermediate
    b=(x509.CertificateRevocationListBuilder().issuer_name(issuer.cert.subject)
       .last_update(now-timedelta(hours=2)).next_update(now+timedelta(hours=-1 if stale else 1))
       .add_extension(x509.AuthorityKeyIdentifier.from_issuer_public_key(issuer.private.public_key()),critical=False)
       .add_extension(x509.CRLNumber(1),critical=False))
    for serial in revoked:
        entry=x509.RevokedCertificateBuilder().serial_number(serial).revocation_date(now-timedelta(minutes=30)).build()
        b=b.add_revoked_certificate(entry)
    return b.sign(issuer.private,hashes.SHA256())

def crl_status(certificate,issuer,list_,now):
    # Solo CRL completa, directa y de este laboratorio, sin DP/indirecta/delta.
    if certificate.issuer!=issuer.subject or list_.issuer!=issuer.subject:return 'emisor distinto'
    if not list_.is_signature_valid(issuer.public_key()):return 'firma invalida'
    if not list_.last_update_utc<=now<list_.next_update_utc:return 'fuera de vigencia'
    return 'revocado' if list_.get_revoked_certificate_by_serial_number(certificate.serial_number) else 'no listado'

def response(lab,status=ocsp.OCSPCertStatus.GOOD,stale=False):
    now=lab.now;issuer=lab.intermediate
    revoked=status==ocsp.OCSPCertStatus.REVOKED
    return (ocsp.OCSPResponseBuilder()
        .add_response(cert=lab.server.cert,issuer=issuer.cert,algorithm=hashes.SHA256(),
        cert_status=status,this_update=now-timedelta(hours=2),next_update=now+timedelta(hours=-1 if stale else 1),
        revocation_time=now-timedelta(hours=3) if revoked else None,
        revocation_reason=x509.ReasonFlags.key_compromise if revoked else None)
        .responder_id(ocsp.OCSPResponderEncoding.NAME,issuer.cert).sign(issuer.private,hashes.SHA256()))

def ocsp_status(certificate,issuer,r,now):
    # Solo un SingleResponse y respondedor emisor directo EC, sin delegación, no red.
    if r.response_status!=ocsp.OCSPResponseStatus.SUCCESSFUL:return 'respuesta no exitosa'
    request=ocsp.OCSPRequestBuilder().add_certificate(certificate,issuer,hashes.SHA256()).build()
    if len(list(r.responses))!=1 or r.responder_name!=issuer.subject or certificate.issuer!=issuer.subject:
        return 'respondedor no admitido'
    try:issuer.public_key().verify(r.signature,r.tbs_response_bytes,ec.ECDSA(r.signature_hash_algorithm))
    except InvalidSignature:return 'firma invalida'
    if (r.serial_number!=request.serial_number or r.issuer_name_hash!=request.issuer_name_hash
        or r.issuer_key_hash!=request.issuer_key_hash or r.hash_algorithm.name!=request.hash_algorithm.name):
        return 'CertID distinto'
    if r.next_update_utc is None or not r.this_update_utc<=now<r.next_update_utc:return 'fuera de vigencia'
    return r.certificate_status.name

if __name__=='__main__':
    l=build();c=l.server.cert;i=l.intermediate.cert
    print('CRL:',crl_status(c,i,crl(l,[c.serial_number]),l.now))
    print('OCSP:',ocsp_status(c,i,response(l),l.now))
    print('OCSP obsoleto:',ocsp_status(c,i,response(l,stale=True),l.now))
