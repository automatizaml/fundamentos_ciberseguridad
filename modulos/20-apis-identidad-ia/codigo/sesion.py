"""Sesión opaca, límites absolutos/inactividad, revocación; reloj de aula."""
from dataclasses import dataclass
import secrets,hashlib
def huella(raw):return hashlib.sha256(raw.encode()).hexdigest()
@dataclass
class Estado:
    principal: str
    alta:int
    ultima:int
    version:int
class Sesiones:
    def __init__(self, absoluto=300, inactividad=60):
        self.datos={};self.absoluto=absoluto;self.inactividad=inactividad
    def crear(self, sujeto, ahora, version):
        raw=secrets.token_urlsafe(32);self.datos[huella(raw)]=Estado(sujeto,ahora,ahora,version);return raw
    def ver(self, raw, ahora, version, activo=True):
        if not isinstance(raw,str) or len(raw)>128:return None
        e=self.datos.get(huella(raw))
        if e is None:return None
        if not activo or e.version!=version or ahora<e.ultima or ahora-e.alta>=self.absoluto or ahora-e.ultima>=self.inactividad:
            self.datos.pop(huella(raw),None);return None
        e.ultima=ahora;return e.principal
    def revocar(self, raw):
        self.datos.pop(huella(raw),None)
    def renovar(self, raw, ahora, version):
        sujeto=self.ver(raw,ahora,version)
        if sujeto is None:return None
        alta=self.datos[huella(raw)].alta
        self.revocar(raw);nuevo=self.crear(sujeto,ahora,version)
        self.datos[huella(nuevo)].alta=alta
        return nuevo

def demo():
    s=Sesiones();r=s.crear("u1",0,1); nuevo=s.renovar(r,10,1)
    return {"antiguo":s.ver(r,11,1),"nuevo":s.ver(nuevo,11,1),"idle":s.ver(nuevo,71,1)}
if __name__=="__main__":print(demo())
