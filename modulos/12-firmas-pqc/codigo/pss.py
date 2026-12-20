"""Inspección de EMSA-PSS a partir de firma propia. Solo SHA-256/salt 32; no firmador casero."""
from hashlib import sha256
from firmas import key,sign,verify
from aula import MENSAJE
def mgf(seed,n):
    if type(seed) is not bytes or type(n) is not int or not 0<=n<=1024:raise ValueError('MGF acotado')
    return b''.join(sha256(seed+i.to_bytes(4,'big')).digest() for i in range((n+31)//32))[:n]
def inspect(pub,message,sig):
    pn=pub.public_numbers();em_bits=pn.n.bit_length()-1;em_len=(em_bits+7)//8
    if len(sig)!=(pn.n.bit_length()+7)//8 or int.from_bytes(sig,'big')>=pn.n:return False
    value=pow(int.from_bytes(sig,'big'),pn.e,pn.n)
    if value>=1<<(8*em_len):return False
    em=value.to_bytes(em_len,'big')
    if em_len<66 or em[-1]!=0xbc:return False
    masked,h=em[:-33],em[-33:-1];unused=8*em_len-em_bits
    if unused and masked[0]>>(8-unused):return False
    db=bytearray(a^b for a,b in zip(masked,mgf(h,len(masked))))
    db[0]&=255>>unused
    pslen=em_len-66
    if db[:pslen]!=bytes(pslen) or db[pslen]!=1:return False
    return h==sha256(bytes(8)+sha256(message).digest()+db[-32:]).digest()
def demo():
    k=key('RSA-PSS');s=sign(k,'RSA-PSS',MENSAJE)
    return len(s),inspect(k.public_key(),MENSAJE,s),verify(k.public_key(),'RSA-PSS',MENSAJE,s)
if __name__=='__main__':print('firma, estructura, biblioteca:',demo())
