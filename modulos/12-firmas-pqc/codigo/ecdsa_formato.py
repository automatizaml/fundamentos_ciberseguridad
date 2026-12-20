"""DER frente a r||s fijo para P-256. No calcula claves ni nonces."""
from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature,encode_dss_signature
from firmas import key,sign,verify
from aula import MENSAJE
N=int('ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551',16)
def raw(sig):
    r,s=decode_dss_signature(sig)
    if not 1<=r<N or not 1<=s<N:raise ValueError('fuera de rango')
    return r.to_bytes(32,'big')+s.to_bytes(32,'big')
def der(buf):
    if type(buf) is not bytes or len(buf)!=64:raise ValueError('longitud')
    r,s=int.from_bytes(buf[:32],'big'),int.from_bytes(buf[32:],'big')
    if not 1<=r<N or not 1<=s<N:raise ValueError('r/s fuera de rango')
    return encode_dss_signature(r,s)
def demo():
    k=key('ECDSA-P256');sig=sign(k,'ECDSA-P256',MENSAJE)
    b=raw(sig)
    return len(sig),len(b),der(b)==sig,verify(k.public_key(),'ECDSA-P256',MENSAJE,der(b))
if __name__=='__main__':print('DER, raw, roundtrip, válida:',demo())
