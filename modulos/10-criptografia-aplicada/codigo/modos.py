"""Demostración de alcance fijo: ECB revela igualdad; CBC y CTR no son AEAD."""
from cryptography.hazmat.primitives.ciphers import Cipher,algorithms,modes
from cryptography.hazmat.primitives import padding

def equal_blocks(data):
    if len(data)%16:raise ValueError("longitud de bloque")
    return [data[i:i+16]==data[:16] for i in range(0,len(data),16)]

def demo():
    # Clave, IV y datos públicos exclusivamente de este vector; ningún secreto.
    data=b'A'*48;k=bytes(16)
    result={}
    for name,mode in [('ECB',modes.ECB()),('CBC',modes.CBC(bytes(16))),('CTR',modes.CTR(bytes(16)))]:
        enc=Cipher(algorithms.AES(k),mode).encryptor()
        result[name]=equal_blocks(enc.update(data)+enc.finalize())
    return result

def padding_demo(n):
    if type(n) is not int or not 0<=n<=64:raise ValueError("longitud acotada")
    p=padding.PKCS7(128).padder()
    return p.update(b'A'*n)+p.finalize()

if __name__=='__main__':
    print('igualdad con primer bloque:',demo())
    print('padding bloque completo:',padding_demo(16)[-16:].hex())
