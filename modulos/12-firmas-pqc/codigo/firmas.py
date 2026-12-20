"""Tres primitivas de firma con biblioteca, claves efímeras y verificación obligatoria."""
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa,ec,ed25519,padding
from aula import MENSAJE,flip

PSS=padding.PSS(mgf=padding.MGF1(hashes.SHA256()),salt_length=32)
def key(alg):
    if alg=='RSA-PSS':return rsa.generate_private_key(public_exponent=65537,key_size=2048)
    if alg=='ECDSA-P256':return ec.generate_private_key(ec.SECP256R1())
    if alg=='Ed25519':return ed25519.Ed25519PrivateKey.generate()
    raise ValueError('algoritmo no permitido')
def sign(k,alg,m):
    if type(m) is not bytes or len(m)>65536:raise ValueError('mensaje')
    if alg=='RSA-PSS' and isinstance(k,rsa.RSAPrivateKey):return k.sign(m,PSS,hashes.SHA256())
    if alg=='ECDSA-P256' and isinstance(k,ec.EllipticCurvePrivateKey) and k.curve.name=='secp256r1':
        return k.sign(m,ec.ECDSA(hashes.SHA256()))
    if alg=='Ed25519' and isinstance(k,ed25519.Ed25519PrivateKey):return k.sign(m)
    raise ValueError('tipo de clave/algoritmo')
def verify(pub,alg,m,sig):
    if type(m) is not bytes or len(m)>65536 or type(sig) is not bytes or not 0<len(sig)<=1024:return False
    try:
        if alg=='RSA-PSS' and isinstance(pub,rsa.RSAPublicKey):pub.verify(sig,m,PSS,hashes.SHA256())
        elif alg=='ECDSA-P256' and isinstance(pub,ec.EllipticCurvePublicKey) and pub.curve.name=='secp256r1':
            pub.verify(sig,m,ec.ECDSA(hashes.SHA256()))
        elif alg=='Ed25519' and isinstance(pub,ed25519.Ed25519PublicKey):pub.verify(sig,m)
        else:return False
        return True
    except (InvalidSignature,ValueError):return False
def demo(alg):
    k=key(alg);s=sign(k,alg,MENSAJE);p=k.public_key()
    return len(s),verify(p,alg,MENSAJE,s),verify(p,alg,flip(MENSAJE),s),verify(p,alg,MENSAJE,flip(s))
if __name__=='__main__':
    for a in ('RSA-PSS','ECDSA-P256','Ed25519'):print(a,demo(a))
