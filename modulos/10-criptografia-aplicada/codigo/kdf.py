"""HKDF de referencia para entradas públicas y comparación con biblioteca."""
import hmac
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from mac import frame

def extract(salt,ikm):
    return hmac.digest(salt or bytes(32),ikm,'sha256')

def expand(prk,info,n):
    if len(prk)!=32 or type(n) is not int or not 1<=n<=255*32:raise ValueError("longitud")
    last=b'';result=b''
    for i in range(1,(n+31)//32+1):
        last=hmac.digest(prk,last+info+bytes([i]),'sha256')
        result+=last
    return result[:n]

def derive(ikm,salt,context,n=32):
    return HKDF(algorithm=hashes.SHA256(),length=n,salt=salt,info=context).derive(ikm)

def labels(ikm,salt,tenant):
    # Solo caso sintético de separación de dominios/salidas, no contraseñas.
    return (derive(ikm,salt,frame(b'curso10',tenant,b'encrypt')),
            derive(ikm,salt,frame(b'curso10',tenant,b'mac')))

if __name__=='__main__':
    ikm=b'\x0b'*22;s=bytes(range(13));i=bytes(range(0xf0,0xfa))
    p=extract(s,ikm);o=expand(p,i,42)
    print('PRK publico:',p.hex(),'\nOKM publico:',o.hex())
    print('coincide:',o==derive(ikm,s,i,42))
