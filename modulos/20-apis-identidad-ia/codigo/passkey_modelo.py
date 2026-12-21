"""Modelo de challenge y firma ECDSA local. NO es WebAuthn ni su wire format."""
import secrets, json
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidSignature

def mensaje(challenge, origen, rp, sujeto):
    return json.dumps([challenge,origen,rp,sujeto],separators=(",",":")).encode()

class Verificador:
    def __init__(self, pub):
        self.pub=pub;self.reto=secrets.token_urlsafe(32);self.consumido=False
    def verificar(self, challenge, origen, rp, sujeto, firma):
        if self.consumido or challenge!=self.reto or (origen,rp,sujeto)!=("https://portal.lab.test","lab.test","u1"):return False
        try:self.pub.verify(firma,mensaje(challenge,origen,rp,sujeto),ec.ECDSA(hashes.SHA256()))
        except (InvalidSignature,ValueError):return False
        self.consumido=True;return True

def demo():
    k=ec.generate_private_key(ec.SECP256R1()); v=Verificador(k.public_key())
    args=(v.reto,"https://portal.lab.test","lab.test","u1")
    f=k.sign(mensaje(*args),ec.ECDSA(hashes.SHA256()))
    return {"origen_distinto":v.verificar(v.reto,"https://otro.lab.test","lab.test","u1",f),
            "valida":v.verificar(*args,f),"repetida":v.verificar(*args,f)}
if __name__=="__main__":print(demo())
