"""Presupuesto de un run: cuota de pasos, bytes y créditos abstractos."""
from dataclasses import dataclass
@dataclass
class Presupuesto:
    pasos:int=3; bytes:int=1024; creditos:int=10
    def reservar(self,n,creditos):
        if type(n) is not int or type(creditos) is not int or n<0 or creditos<0:return False
        if self.pasos<=0 or n>self.bytes or creditos>self.creditos:return False
        self.pasos-=1;self.bytes-=n;self.creditos-=creditos;return True
def demo():
    p=Presupuesto()
    return {"ok":p.reservar(100,3),"exceso":p.reservar(1000,3),"negativo":p.reservar(-1,1),
            "restante":[p.pasos,p.bytes,p.creditos]}
if __name__=="__main__":print(demo())
