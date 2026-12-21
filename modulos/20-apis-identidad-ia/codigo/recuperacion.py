"""Códigos de recuperación de alta entropía, sólo en memoria."""
import hashlib,secrets
class Recuperacion:
    def __init__(self):
        self.hashes=set()
    def emitir(self):
        raw=secrets.token_urlsafe(32); self.hashes.add(hashlib.sha256(raw.encode()).digest());return raw
    def consumir(self, raw):
        if not isinstance(raw,str) or len(raw)>100: return False
        digest=hashlib.sha256(raw.encode()).digest()
        if digest not in self.hashes:return False
        self.hashes.remove(digest);return True

def demo():
    r=Recuperacion();c=r.emitir()
    return {"primero":r.consumir(c),"repetido":r.consumir(c),"desconocido":r.consumir("fixture")}
if __name__=="__main__":print(demo())
