"""Modelo local de sobre DEK/KEK, metadata de confianza y rewrap.
No KMS, HSM, persistencia, servicio de red ni autorización de usuarios."""
from dataclasses import dataclass,replace
from cryptography.hazmat.primitives.keywrap import aes_key_wrap,aes_key_unwrap
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import secrets
from mac import frame

@dataclass(frozen=True)
class Envelope:
    version: int
    kid: str
    wrapped: bytes
    nonce: bytes
    ciphertext: bytes

def aad(tenant,doc):
    return frame(b'curso10-envelope-v1',tenant,doc)

def validate(e):
    if (type(e.version) is not int or e.version!=1 or e.kid not in ('v1','v2')
        or type(e.wrapped) is not bytes or len(e.wrapped)!=40
        or type(e.nonce) is not bytes or len(e.nonce)!=12
        or type(e.ciphertext) is not bytes or not 16<=len(e.ciphertext)<=65552):
        raise ValueError("sobre invalido")

class Vault:
    """Simulación de almacenamiento de KEK; claves efímeras, nunca imprimir."""
    def __init__(self):
        self._keys={'v1':secrets.token_bytes(32)}
        self.active='v1'
    def rotate(self):
        if self.active!='v1':raise ValueError("modelo acotado a dos versiones")
        self._keys['v2']=secrets.token_bytes(32);self.active='v2'
    def seal(self,tenant,doc,data):
        if type(data) is not bytes or len(data)>65536:raise ValueError("datos de aula")
        d=secrets.token_bytes(32);n=secrets.token_bytes(12)
        c=AESGCM(d).encrypt(n,data,aad(tenant,doc))
        return Envelope(1,self.active,aes_key_wrap(self._keys[self.active],d),n,c)
    def _unwrap(self,e):
        validate(e)
        if e.kid not in self._keys:raise ValueError("KEK no disponible")
        return aes_key_unwrap(self._keys[e.kid],e.wrapped)
    def open(self,e,tenant,doc):
        return AESGCM(self._unwrap(e)).decrypt(e.nonce,e.ciphertext,aad(tenant,doc))
    def rewrap(self,e,tenant,doc):
        # Verifica que el sobre está ligado al objeto esperado antes de migrar.
        d=self._unwrap(e)
        AESGCM(d).decrypt(e.nonce,e.ciphertext,aad(tenant,doc))
        return replace(e,kid=self.active,wrapped=aes_key_wrap(self._keys[self.active],d))
    def retire(self,kid,remaining):
        # Precondición ilustrativa, inventario confiable y completo externo.
        if kid==self.active or kid not in self._keys or type(remaining) is not int or remaining!=0:
            raise ValueError("no retirar")
        del self._keys[kid]

if __name__=='__main__':
    v=Vault();e=v.seal(b'A',b'D1',b'contrato ficticio')
    v.rotate();e2=v.rewrap(e,b'A',b'D1')
    print('version:',e.kid,e2.kid,'cuerpo sin cambio:',e.ciphertext==e2.ciphertext,'lectura:',v.open(e2,b'A',b'D1')==b'contrato ficticio')
