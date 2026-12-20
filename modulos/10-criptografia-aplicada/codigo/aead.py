"""AEAD real mediante biblioteca mantenida, exclusivamente laboratorio en memoria."""
from cryptography.hazmat.primitives.ciphers.aead import AESGCM,ChaCha20Poly1305
from cryptography.exceptions import InvalidTag
from dataclasses import dataclass
import secrets
from mac import frame

@dataclass(frozen=True)
class Record:
    alg: str
    nonce: bytes
    ciphertext: bytes

def primitive(alg,key):
    if alg not in ('AES256GCM','CHACHA20POLY1305') or type(key) is not bytes or len(key)!=32:
        raise ValueError("perfil de aula explícito")
    return AESGCM(key) if alg=='AES256GCM' else ChaCha20Poly1305(key)

def context(alg,tenant,document):
    return frame(b'curso10-registro-v1',alg.encode('ascii'),tenant,document)

def seal_once(alg,tenant,document,data):
    # Una clave NUEVA de 256 bits por operación; no reutilizar para cifrar.
    if type(data) is not bytes or len(data)>65536:raise ValueError("datos sintéticos acotados")
    key=secrets.token_bytes(32);nonce=secrets.token_bytes(12)
    c=primitive(alg,key).encrypt(nonce,data,context(alg,tenant,document))
    return key,Record(alg,nonce,c)

def open_record(key,r,tenant,document):
    if type(r.nonce) is not bytes or len(r.nonce)!=12 or type(r.ciphertext) is not bytes or not 16<=len(r.ciphertext)<=65552:
        raise ValueError("formato")
    return primitive(r.alg,key).decrypt(r.nonce,r.ciphertext,context(r.alg,tenant,document))

if __name__=='__main__':
    for alg in ('AES256GCM','CHACHA20POLY1305'):
        key,r=seal_once(alg,b'A',b'D1',b'doc sintetico')
        print(alg,len(r.ciphertext),open_record(key,r,b'A',b'D1')==b'doc sintetico')
        try:open_record(key,r,b'B',b'D1')
        except InvalidTag:print('AAD distinta: rechazada')
