"""Ciclo de keys confiables de aula; no descarga JWKS ni usa URL externa."""
from jwt_seguro import Emisor,validar
class Anillo:
    def __init__(self,e):self.claves=e.claves.copy()
    def agregar(self,kid,pub):
        if kid in self.claves:raise ValueError("kid repetido")
        self.claves[kid]=pub
    def retirar(self,kid):self.claves.pop(kid,None)
def demo():
    e=Emisor();a=Anillo(e);viejo=e.emitir()
    n=Emisor();n.kid="aula-2";a.agregar(n.kid,n.claves[n.kid])
    ambos=[validar(x,a.claves) is not None for x in (viejo,n.emitir())]
    a.retirar(e.kid)
    return {"solapamiento":ambos,"retirado":validar(viejo,a.claves) is None,
            "nuevo":validar(n.emitir(),a.claves) is not None}
if __name__=="__main__":print(demo())
