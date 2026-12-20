"""RSA-OAEP envuelve DEK generada una vez; AES-GCM para documentos sintéticos."""
from cryptography.hazmat.primitives.asymmetric import rsa,padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from dataclasses import dataclass
import secrets
from mac import frame

def make_key():
    return rsa.generate_private_key(public_exponent=65537,key_size=2048)

def oaep():
    return padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),algorithm=hashes.SHA256(),label=b'curso10-rsa-dek-v1')

def capacity(bits,hsize=32):
    return (bits+7)//8-2*hsize-2

@dataclass(frozen=True)
class Hybrid:
    wrapped: bytes
    nonce: bytes
    ct: bytes

def seal(public,tenant,data):
    if len(data)>65536:raise ValueError("laboratorio")
    dek=secrets.token_bytes(32);n=secrets.token_bytes(12)
    return Hybrid(public.encrypt(dek,oaep()),n,AESGCM(dek).encrypt(n,data,frame(b'curso10-rsa-v1',tenant)))

def unseal(private,tenant,r):
    if len(r.wrapped)!=(private.key_size+7)//8 or len(r.nonce)!=12 or not 16<=len(r.ct)<=65552:
        raise ValueError("formato de aula")
    dek=private.decrypt(r.wrapped,oaep())
    if len(dek)!=32:raise ValueError("DEK")
    return AESGCM(dek).decrypt(r.nonce,r.ct,frame(b'curso10-rsa-v1',tenant))

if __name__=='__main__':
    k=make_key();r=seal(k.public_key(),b'A',b'documento sintetico')
    print('capacidad OAEP:',capacity(k.key_size),'envoltura:',len(r.wrapped),'valida:',unseal(k,b'A',r)==b'documento sintetico')
