"""JWS compacto Ed25519, perfil aula fijo alg=Ed25519/kid. No JWT, no autenticación de sesiones."""
import base64,re
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey,Ed25519PublicKey
from cryptography.exceptions import InvalidSignature
from canon import canonical,parse
HEADER={'alg':'Ed25519','kid':'aula-1'}
def b64(b):return base64.urlsafe_b64encode(b).rstrip(b'=')
def un64(b):
    if type(b) is not bytes or len(b)>12000 or re.fullmatch(rb'[A-Za-z0-9_-]*',b) is None:raise ValueError('base64url')
    try:r=base64.urlsafe_b64decode(b+b'='*((-len(b))%4))
    except Exception as e:raise ValueError('base64url') from e
    if b64(r)!=b:raise ValueError('no canónico')
    return r
def create(k,payload):
    raw=b64(canonical(HEADER))+b'.'+b64(canonical(payload))
    return raw+b'.'+b64(k.sign(raw))
def check(pub,token):
    if not isinstance(pub,Ed25519PublicKey) or type(token) is not bytes or len(token)>18000:return False
    try:
        h,p,s=token.split(b'.')
        if parse(un64(h))!=HEADER or un64(h)!=canonical(HEADER):return False
        data=un64(p)
        if canonical(parse(data))!=data:return False
        pub.verify(un64(s),h+b'.'+p);return True
    except (InvalidSignature,ValueError,UnicodeError):return False
def demo():
    k=Ed25519PrivateKey.generate();t=create(k,{'documento':'A-001','revision':2})
    return check(k.public_key(),t),check(k.public_key(),t+b'='),check(Ed25519PrivateKey.generate().public_key(),t)
if __name__=='__main__':print('válido, codificación alterada, clave ajena:',demo())
