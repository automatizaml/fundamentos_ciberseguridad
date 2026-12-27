"""CA efímera y certificado localhost para TLS de laboratorio, nunca confianza global."""
from datetime import datetime, timedelta, timezone
from ipaddress import ip_address
from pathlib import Path
from cryptography import x509
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.x509.oid import NameOID,ExtendedKeyUsageOID
from .crypto import write_private

def generate(root):
    root=Path(root);root.mkdir(mode=0o700,exist_ok=False)
    now=datetime.now(timezone.utc)
    ca_key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
    ca_name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,"LAB32 ephemeral CA")])
    ca=x509.CertificateBuilder().subject_name(ca_name).issuer_name(ca_name).public_key(ca_key.public_key()).serial_number(
        x509.random_serial_number()).not_valid_before(now-timedelta(minutes=5)).not_valid_after(now+timedelta(days=7)).add_extension(
        x509.BasicConstraints(ca=True,path_length=0),critical=True).add_extension(
        x509.KeyUsage(digital_signature=False,content_commitment=False,key_encipherment=False,data_encipherment=False,
          key_agreement=False,key_cert_sign=True,crl_sign=True,encipher_only=None,decipher_only=None),critical=True).add_extension(
        x509.SubjectKeyIdentifier.from_public_key(ca_key.public_key()),critical=False).sign(ca_key,hashes.SHA256())
    leaf_key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
    leaf=x509.CertificateBuilder().subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,"localhost")])).issuer_name(ca_name).public_key(
        leaf_key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(now-timedelta(minutes=5)).not_valid_after(
        now+timedelta(days=3)).add_extension(x509.BasicConstraints(ca=False,path_length=None),critical=True).add_extension(
        x509.SubjectAlternativeName([x509.DNSName("localhost"),x509.DNSName("lab.test"),x509.IPAddress(ip_address("127.0.0.1"))]),critical=False).add_extension(
        x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]),critical=False).add_extension(
        x509.KeyUsage(digital_signature=True,content_commitment=False,key_encipherment=True,data_encipherment=False,
          key_agreement=False,key_cert_sign=False,crl_sign=False,encipher_only=None,decipher_only=None),critical=True).add_extension(
        x509.AuthorityKeyIdentifier.from_issuer_public_key(ca_key.public_key()),critical=False).sign(ca_key,hashes.SHA256())
    write_private(root/"ca.pem",ca.public_bytes(serialization.Encoding.PEM))
    write_private(root/"server.pem",leaf.public_bytes(serialization.Encoding.PEM))
    write_private(root/"server-key.pem",leaf_key.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption()))
    # CA private key is never written; cert expires, regenerate new directory.
if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("directory");a=p.parse_args();generate(a.directory)
    print("TLS generado para laboratorio; CA no instalada globalmente.")
