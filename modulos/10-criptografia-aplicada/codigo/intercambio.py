"""Acuerdo X25519 con HKDF en un solo proceso, no protocolo ni autenticación remota."""
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey,X25519PublicKey
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from kdf import derive
from mac import frame
import secrets

def pub(k):
    return k.public_key().public_bytes(serialization.Encoding.Raw,serialization.PublicFormat.Raw)

def context(a,b):
    if len(a)!=32 or len(b)!=32:raise ValueError("publicas X25519")
    return frame(b'curso10-x25519-v1',a,b)

def session(private,other,salt,transcript):
    shared=private.exchange(X25519PublicKey.from_public_bytes(other))
    if shared==bytes(32):raise ValueError("secreto compartido nulo")
    return derive(shared,salt,transcript)

def exchange_demo():
    a,b=X25519PrivateKey.generate(),X25519PrivateKey.generate()
    a_pub,b_pub=pub(a),pub(b)
    salt=secrets.token_bytes(32);ctx=context(a_pub,b_pub)
    ka,kb=session(a,b_pub,salt,ctx),session(b,a_pub,salt,ctx)
    n=secrets.token_bytes(12)
    c=AESGCM(ka).encrypt(n,b'mensaje sintetico',ctx)
    return ka==kb,AESGCM(kb).decrypt(n,c,ctx)==b'mensaje sintetico'

if __name__=='__main__':print('acuerdo y autenticidad de datos:',exchange_demo())
