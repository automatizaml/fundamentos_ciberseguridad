"""HMAC TOTP real sobre semilla efímera; ventana y consumo de modelo."""
import hmac, hashlib, secrets
from dataclasses import dataclass, field

def codigo(semilla, paso):
    if not 0<=paso<2**64: raise ValueError("paso")
    mac=hmac.new(semilla,paso.to_bytes(8,"big"),hashlib.sha1).digest()
    offset=mac[-1]&15
    n=int.from_bytes(mac[offset:offset+4],"big")&0x7fffffff
    return f"{n%1000000:06d}"

@dataclass
class Verificador:
    semilla: bytes=field(default_factory=lambda:secrets.token_bytes(20))
    ultimo: int=-1
    def verificar(self, recibido, segundos):
        if not isinstance(recibido,str) or len(recibido)!=6 or not recibido.isascii() or not recibido.isdigit() or segundos<30: return False
        paso=segundos//30
        for candidato in (paso,paso-1,paso+1):
            if candidato>self.ultimo and hmac.compare_digest(codigo(self.semilla,candidato),recibido):
                self.ultimo=candidato
                return True
        return False

def demo():
    v=Verificador(); c=codigo(v.semilla,10)
    return {"acepta":v.verificar(c,300),"replay":v.verificar(c,300),
            "siguiente":v.verificar(codigo(v.semilla,12),360)}

if __name__=="__main__": print(demo())
