"""PKI privada y efímera exclusivamente para un laboratorio sin red pública."""
from cryptography import x509
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID,ExtendedKeyUsageOID
from dataclasses import dataclass
from datetime import datetime,timezone,timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import contextmanager
import os,ipaddress

HOST='portal.test'
CLIENT_URI='spiffe://curso.test/tenant/A/service/api'
def key():return ec.generate_private_key(ec.SECP256R1())
def name(cn):return x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,cn)])
def ku(ca):
    return x509.KeyUsage(digital_signature=not ca,content_commitment=False,key_encipherment=False,
        data_encipherment=False,key_agreement=False,key_cert_sign=ca,crl_sign=ca,encipher_only=False,decipher_only=False)

@dataclass(frozen=True)
class Pair:
    private: object
    cert: x509.Certificate

def certificate(cn,issuer,now,public,*,self_signer=None,ca=False,path_length=None,
                dns=None,ip=False,uri=None,client=False,before=-1,after=7,extra=None,force_ku=None):
    subject=name(cn)
    signing=issuer.private if issuer else self_signer
    if signing is None:raise ValueError("firma requiere emisor")
    builder=(x509.CertificateBuilder().subject_name(subject)
        .issuer_name(issuer.cert.subject if issuer else subject)
        .public_key(public).serial_number(x509.random_serial_number())
        .not_valid_before(now+timedelta(days=before)).not_valid_after(now+timedelta(days=after))
        .add_extension(x509.BasicConstraints(ca=ca,path_length=path_length),critical=True)
        .add_extension(ku(ca) if force_ku is None else force_ku,critical=True)
        .add_extension(x509.SubjectKeyIdentifier.from_public_key(public),critical=False)
        .add_extension(x509.AuthorityKeyIdentifier.from_issuer_public_key(signing.public_key()),critical=False))
    if not ca:
        items=[]
        if dns is not None:items.append(x509.DNSName(dns))
        if ip:items.append(x509.IPAddress(ipaddress.ip_address('127.0.0.1')))
        if uri:items.append(x509.UniformResourceIdentifier(uri))
        if items:builder=builder.add_extension(x509.SubjectAlternativeName(items),critical=False)
        builder=builder.add_extension(x509.ExtendedKeyUsage([
            ExtendedKeyUsageOID.CLIENT_AUTH if client else ExtendedKeyUsageOID.SERVER_AUTH]),critical=False)
    if extra:builder=builder.add_extension(extra,critical=True)
    return builder.sign(signing,hashes.SHA256())

def issue(cn,issuer,now,*,private=None,**options):
    private=private or key()
    return Pair(private,certificate(cn,issuer,now,private.public_key(),self_signer=private,**options))

@dataclass(frozen=True)
class Lab:
    now: datetime
    root: Pair
    intermediate: Pair
    server: Pair
    client: Pair

def build(now=None):
    now=now or datetime.now(timezone.utc)
    root=issue('CA raiz de aula',None,now,ca=True,path_length=1,after=30)
    inter=issue('CA emisora de aula',root,now,ca=True,path_length=0,after=14)
    server=issue('CN no usado como identidad',inter,now,dns=HOST,ip=True)
    client=issue('Cliente aula A',inter,now,uri=CLIENT_URI,client=True)
    return Lab(now,root,inter,server,client)

def pem(cert):return cert.public_bytes(serialization.Encoding.PEM)
def der(cert):return cert.public_bytes(serialization.Encoding.DER)

def _write(path,data):
    # Archivo exclusivamente bajo TemporaryDirectory de este proceso, nuevo, modo privado.
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'wb') as f:f.write(data)

@contextmanager
def files(lab,server=None,client=None):
    server=server or lab.server;client=client or lab.client
    with TemporaryDirectory(prefix='pki-aula-') as d:
        p=Path(d)
        for tag,pair in [('server',server),('client',client)]:
            _write(p/(tag+'.key'),pair.private.private_bytes(serialization.Encoding.PEM,
                   serialization.PrivateFormat.PKCS8,serialization.NoEncryption()))
            _write(p/(tag+'.pem'),pem(pair.cert))
            _write(p/(tag+'-chain.pem'),pem(pair.cert)+pem(lab.intermediate.cert))
        _write(p/'root.pem',pem(lab.root.cert));_write(p/'inter.pem',pem(lab.intermediate.cert))
        yield p
    # No garantía de borrado forense. No instalar trust anchor en el sistema.

if __name__=='__main__':
    l=build()
    print('raiz:',l.root.cert.extensions.get_extension_for_class(x509.BasicConstraints).value)
    print('emisor:',l.intermediate.cert.extensions.get_extension_for_class(x509.BasicConstraints).value)
    print('SAN:',l.server.cert.extensions.get_extension_for_class(x509.SubjectAlternativeName).value)
    print('privadas no exportadas; tres roles de cadena')
