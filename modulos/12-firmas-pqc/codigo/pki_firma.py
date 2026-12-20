"""CA, firmante y TSA independientes (laboratorio; no certificados acreditados)."""
from datetime import datetime,timezone,timedelta
from dataclasses import dataclass
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID,ExtendedKeyUsageOID
from aula import cert_bytes,priv_bytes,write

@dataclass(frozen=True)
class Pair:
    key:object
    cert:x509.Certificate
def issue(cn,now,issuer=None,tsa=False):
    key=ec.generate_private_key(ec.SECP256R1())
    name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,cn)])
    ca=issuer is None
    sigkey=key if ca else issuer.key
    b=(x509.CertificateBuilder().subject_name(name).issuer_name(name if ca else issuer.cert.subject)
       .public_key(key.public_key()).serial_number(x509.random_serial_number())
       .not_valid_before(now-timedelta(days=1)).not_valid_after(now+timedelta(days=30 if ca else 7))
       .add_extension(x509.BasicConstraints(ca=ca,path_length=0 if ca else None),critical=True)
       .add_extension(x509.KeyUsage(digital_signature=not ca,content_commitment=not ca,key_encipherment=False,
         data_encipherment=False,key_agreement=False,key_cert_sign=ca,crl_sign=ca,encipher_only=False,decipher_only=False),critical=True)
       .add_extension(x509.SubjectKeyIdentifier.from_public_key(key.public_key()),False)
       .add_extension(x509.AuthorityKeyIdentifier.from_issuer_public_key(sigkey.public_key()),False))
    if not ca:b=b.add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.TIME_STAMPING if tsa else ExtendedKeyUsageOID.EMAIL_PROTECTION]),critical=tsa)
    return Pair(key,b.sign(sigkey,hashes.SHA256()))
@dataclass(frozen=True)
class Lab:
    root:Pair
    signer:Pair
    tsa:Pair
def build():
    now=datetime.now(timezone.utc);r=issue('CA solo laboratorio',now)
    return Lab(r,issue('Firmante sintetico A',now,r),issue('TSA sintetica',now,r,True))
def fingerprint(cert):return cert.fingerprint(hashes.SHA256()).hex()
def export(p,l,tsa=False):
    pair=l.tsa if tsa else l.signer
    write(p/'root.pem',cert_bytes(l.root.cert))
    write(p/'leaf.pem',cert_bytes(pair.cert))
    write(p/'leaf.key',priv_bytes(pair.key))
if __name__=='__main__':
    l=build()
    for x in (l.root,l.signer,l.tsa):
        print(x.cert.subject.rfc4514_string(),len(fingerprint(x.cert)))
