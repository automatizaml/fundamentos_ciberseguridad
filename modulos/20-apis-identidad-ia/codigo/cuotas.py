"""Presupuesto de intentos con reloj lógico; no implementa login."""
from dataclasses import dataclass, field
@dataclass
class Presupuesto:
    maximo: int=3
    ventana: int=60
    intentos: dict=field(default_factory=dict)
    def admitir(self, sujeto, ahora):
        clave=(sujeto,ahora//self.ventana)
        usados=self.intentos.get(clave,0)
        if usados>=self.maximo: return False
        self.intentos[clave]=usados+1
        return True

def demo():
    p=Presupuesto()
    return {"A":[p.admitir("A",0) for _ in range(4)],"B":p.admitir("B",0),"nueva":p.admitir("A",60)}

if __name__=="__main__": print(demo())
