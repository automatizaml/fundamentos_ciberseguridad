"""Comandos fijos OpenSSL sobre una PKI propia temporal, sin red ni exportar privadas."""
from pki import build,files,key,_write
from csr import request
from revocacion import crl
from cryptography.hazmat.primitives import serialization
import subprocess

def run(which):
    l=build()
    with files(l) as p:
        _write(p/'request.pem',request(key()).public_bytes(serialization.Encoding.PEM))
        _write(p/'revoked.pem',crl(l,[l.server.cert.serial_number]).public_bytes(serialization.Encoding.PEM))
        _write(p/'clear.pem',crl(l).public_bytes(serialization.Encoding.PEM))
        verify=['verify','-CAfile','root.pem','-no-CApath','-no-CAstore']
        base=verify+['-untrusted','inter.pem','-purpose','sslserver','-verify_hostname','portal.test']
        cases={
            'verify':(base+['-x509_strict','server.pem'],True),
            'missing-intermediate':(verify+['server.pem'],False),
            'wrong-name':(verify+['-untrusted','inter.pem','-verify_hostname','other.test','server.pem'],False),
            'verify-ip':(verify+['-untrusted','inter.pem','-verify_ip','127.0.0.1','server.pem'],True),
            'wrong-ip':(verify+['-untrusted','inter.pem','-verify_ip','127.0.0.2','server.pem'],False),
            'purpose-client':(verify+['-untrusted','inter.pem','-purpose','sslclient','server.pem'],False),
            'verify-client':(verify+['-untrusted','inter.pem','-purpose','sslclient','client.pem'],True),
            'crl-revoked':(base+['-crl_check','-CRLfile','revoked.pem','server.pem'],False),
            'crl-clear':(base+['-crl_check','-CRLfile','clear.pem','server.pem'],True),
            'x509-subject':(['x509','-in','server.pem','-noout','-subject'],True),
            'x509-issuer':(['x509','-in','server.pem','-noout','-issuer'],True),
            'x509-dates':(['x509','-in','server.pem','-noout','-dates'],True),
            'x509-san':(['x509','-in','server.pem','-noout','-ext','subjectAltName'],True),
            'x509-ku':(['x509','-in','server.pem','-noout','-ext','keyUsage,extendedKeyUsage'],True),
            'x509-bc':(['x509','-in','inter.pem','-noout','-ext','basicConstraints'],True),
            'x509-fingerprint':(['x509','-in','server.pem','-noout','-sha256','-fingerprint'],True),
            'x509-serial':(['x509','-in','server.pem','-noout','-serial'],True),
            'x509-checkend':(['x509','-in','server.pem','-noout','-checkend','86400'],True),
            'x509-checkend-late':(['x509','-in','server.pem','-noout','-checkend','1209600'],False),
            'csr':(['req','-in','request.pem','-noout','-verify'],True),
            'crl':(['crl','-in','revoked.pem','-noout','-issuer','-lastupdate','-nextupdate'],True),
            'asn1':(['asn1parse','-in','server.pem','-inform','PEM','-i'],True),
        }
        if which not in cases:raise ValueError('caso no permitido')
        argv,expected=cases[which]
        res=subprocess.run(['openssl',*argv],cwd=p,capture_output=True,text=True,timeout=5)
        return (res.returncode==0)==expected,expected

if __name__=='__main__':
    import sys
    ok,expected=run(sys.argv[1] if len(sys.argv)==2 else 'verify')
    print('resultado coincide:',ok,'éxito esperado:',expected)
    if not ok:raise SystemExit(1)
