"""Manifiesto firmado de una aceptación sintética; la clave de servicio no es la del usuario."""
from dataclasses import dataclass
from hashlib import sha256
from canon import canonical,frame
from firmas import key,sign,verify
from aula import MENSAJE,flip
def hashhex(b):return sha256(b).hexdigest()
def manifest(tenant,document,revision,actor,content,consent='texto-v1',event='E-001'):
    if tenant not in ('A','B') or actor not in ('usuario-A','usuario-B') or type(revision) is not int or revision<1 or type(content) is not bytes:raise ValueError('perfil')
    return {'v':1,'tenant':tenant,'document':document,'revision':revision,'actor':actor,
            'sha256':hashhex(content),'consent_text':consent,'event':event,'intent':'aceptar','time_claim':'2026-12-20T12:00:00Z'}
def binding(m):return frame(b'consentimiento-aula/v1',canonical(m))
def validate(pub,m,signature,content,tenant,document,actor,revision):
    try:
        expected={'tenant':tenant,'document':document,'actor':actor,'revision':revision,'sha256':hashhex(content),'v':1,'intent':'aceptar'}
        return all(m.get(k)==v for k,v in expected.items()) and verify(pub,'Ed25519',binding(m),signature)
    except (ValueError,TypeError,AttributeError):return False
def demo():
    k=key('Ed25519');m=manifest('A','D-001',1,'usuario-A',MENSAJE)
    s=sign(k,'Ed25519',binding(m));p=k.public_key()
    return validate(p,m,s,MENSAJE,'A','D-001','usuario-A',1),validate(p,m,s,flip(MENSAJE),'A','D-001','usuario-A',1),validate(p,m,s,MENSAJE,'B','D-001','usuario-A',1)
if __name__=='__main__':print('válida, otro documento binario, tenant ajeno:',demo())
