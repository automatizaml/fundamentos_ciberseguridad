"""Traza HKDF TLS 1.3 con vector público RFC 8448 §3. No claves de sesiones reales."""
from hashlib import sha256
import hmac

def extract(salt,ikm):return hmac.digest(salt,ikm,'sha256')
def label(name,context,length):
    if type(name) is not bytes or not 1<=len(name)<=249 or type(context) is not bytes or len(context)>255 or type(length) is not int or not 1<=length<=8160:
        raise ValueError('HkdfLabel acotado')
    full=b'tls13 '+name
    return length.to_bytes(2,'big')+bytes([len(full)])+full+bytes([len(context)])+context

def expand(prk,info,length):
    if len(prk)!=32 or not 1<=length<=8160:raise ValueError('SHA256')
    out=b'';t=b''
    for i in range(1,(length+31)//32+1):
        t=hmac.digest(prk,t+info+bytes([i]),'sha256');out+=t
    return out[:length]

def expand_label(prk,name,context,length):return expand(prk,label(name,context,length),length)
def nonce(iv,sequence):
    if type(iv) is not bytes or len(iv)!=12 or type(sequence) is not int or not 0<=sequence<2**64:
        raise ValueError('nonce simbólico')
    return bytes(a^b for a,b in zip(iv,sequence.to_bytes(12,'big')))

def trace():
    z=bytes(32);empty=sha256(b'').digest()
    early=extract(z,z)
    derived=expand_label(early,b'derived',empty,32)
    shared=bytes.fromhex('8bd4054fb55b9d63fdfbacf9f04b9f0d35e6d63f537563efd46272900f89492d')
    handshake=extract(derived,shared)
    th=bytes.fromhex('860c06edc07858ee8e78f0e7428c58edd6b43f2ca3e6e95f02ed063cf0e1cad8')
    c=expand_label(handshake,b'c hs traffic',th,32)
    s=expand_label(handshake,b's hs traffic',th,32)
    master=extract(expand_label(handshake,b'derived',empty,32),z)
    finished_key=expand_label(s,b'finished',b'',32)
    return {n:v.hex() for n,v in [('early',early),('derived',derived),('handshake',handshake),
        ('c_hs',c),('s_hs',s),('master',master),('server_finished_key',finished_key)]}

if __name__=='__main__':
    for k,v in trace().items():print(k,v)
