"""SHA-3, SHAKE y codificaciones de bytes públicos; no canoniza JSON general."""
import hashlib,base64,binascii,unicodedata,json

def sha_family(m):
    if type(m) is not bytes or len(m)>4096:raise ValueError("bytes de aula")
    return {x:hashlib.new(x,m).hexdigest() for x in ('sha256','sha512','sha3_256','sha3_512')}

def canonical_demo():
    a="café";b=unicodedata.normalize('NFD',a)
    x=b'{"a":1,"b":2}';y=b'{ "b":2, "a":1 }'
    return a.encode()!=b.encode(),unicodedata.normalize('NFC',b)==a,json.loads(x)==json.loads(y),hashlib.sha256(x).digest()!=hashlib.sha256(y).digest()

def decode64(s):
    # Perfil de aula: base64 estándar, padding obligatorio y forma canónica.
    if type(s) is not bytes or len(s)>8192:raise ValueError("formato")
    try:b=base64.b64decode(s,validate=True)
    except binascii.Error as e:raise ValueError("base64 invalida") from e
    if base64.b64encode(b)!=s:raise ValueError("forma no canonica")
    return b

def xof(m,n):
    if type(m) is not bytes or len(m)>4096 or type(n) is not int or not 1<=n<=128:
        raise ValueError("perfil")
    return hashlib.shake_128(m).digest(n)

if __name__=='__main__':
    print('SHA3-256',sha_family(b'abc')['sha3_256'])
    print('SHAKE128 16',xof(b'abc',16).hex())
    print('distinciones UTF-8 y JSON',canonical_demo())
    print('Base64 round trip',decode64(base64.b64encode(b'abc'))==b'abc')
