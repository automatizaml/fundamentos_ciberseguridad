"""Verificador Argon2id acotado; nunca leer contraseñas reales ni datos del host."""
from cryptography.hazmat.primitives.kdf.argon2 import Argon2id
from cryptography.exceptions import InvalidKey
from dataclasses import dataclass,replace
import secrets,hashlib,hmac

@dataclass(frozen=True)
class PasswordRecord:
    salt: bytes
    digest: bytes
    memory_kib: int=19456
    iterations: int=2
    lanes: int=1
    algorithm: str='argon2id-v19'

def params(record):
    # Admitimos solo dos perfiles de aula; no derivar con parámetros arbitrarios.
    if (record.algorithm!='argon2id-v19' or
        (record.memory_kib,record.iterations,record.lanes) not in ((19456,2,1),(65536,3,1))
        or type(record.salt) is not bytes or len(record.salt)!=16
        or type(record.digest) is not bytes or len(record.digest)!=32):
        raise ValueError("perfil rechazado")
    return Argon2id(salt=record.salt,length=32,iterations=record.iterations,
                    lanes=record.lanes,memory_cost=record.memory_kib)

def validate_password(p):
    if type(p) is not bytes or not 1<=len(p)<=256:raise ValueError("bytes de aula 1..256")

def register(p,new=False):
    validate_password(p)
    r=PasswordRecord(secrets.token_bytes(16),bytes(32),65536 if new else 19456,3 if new else 2)
    return replace(r,digest=params(r).derive(p))

def verify(p,r):
    validate_password(p)
    try:params(r).verify(p,r.digest)
    except InvalidKey:return False
    return True

def upgrade(p,r):
    if not verify(p,r):return None
    return r if r.memory_kib==65536 else register(p,new=True)

def pbkdf_demo():
    # Vector sintético de demostración, 600k iteraciones; no salida de secretos.
    return len(hashlib.pbkdf2_hmac('sha256',b'demo',b'sal publica demo',600000,32))

def scrypt_demo():
    # Perfil pequeño explícitamente de prueba, NO recomendación producción.
    return len(hashlib.scrypt(b'demo',salt=b'sal publica demo',n=2**14,r=8,p=1,dklen=32,maxmem=64*2**20))

if __name__=='__main__':
    p=b'clave de aula ficticia';r=register(p)
    print('Argon2id valida/no valida:',verify(p,r),verify(b'otra',r))
    n=upgrade(p,r)
    print('actualizacion:',n.memory_kib,n.iterations,verify(p,n))
    print('otras KDF, longitudes:',pbkdf_demo(),scrypt_demo())
