"""KDF real para un secreto ficticio; parámetros acotados de aula."""
import hashlib, hmac, secrets
from dataclasses import dataclass

@dataclass(frozen=True)
class Registro:
    N: int
    r: int
    p: int
    sal: bytes
    digest: bytes

def derivar(frase, sal):
    if not isinstance(frase,str) or len(frase.encode())>1024 or len(sal)!=16:
        raise ValueError("entrada")
    # Parámetro de aula, no recomendación productiva.
    return hashlib.scrypt(frase.encode(),salt=sal,n=2**14,r=8,p=1,dklen=32,maxmem=64*1024*1024)

def alta(frase):
    sal=secrets.token_bytes(16)
    return Registro(2**14,8,1,sal,derivar(frase,sal))

def verificar(frase, registro):
    if (registro.N,registro.r,registro.p)!=(2**14,8,1):
        return False
    try: return hmac.compare_digest(derivar(frase,registro.sal),registro.digest)
    except (ValueError,TypeError): return False

def demo():
    uno=alta("frase ficticia larga aula"); dos=alta("frase ficticia larga aula")
    return {"valida":verificar("frase ficticia larga aula",uno),
            "distinta":not verificar("otra frase aula",uno), "sales_distintas":uno.sal!=dos.sal,
            "bytes":len(uno.digest)}

if __name__=="__main__": print(demo())
