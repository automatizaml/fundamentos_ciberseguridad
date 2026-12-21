"""Modelo de reserva de memoria, pids y CPU, no cambia cgroups."""
from dataclasses import dataclass
@dataclass
class Limite:
    m:int=256;p:int=8;cpu:int=100
    def reservar(self,m,p,cpu):
        if any(type(x) is not int or x<0 for x in (m,p,cpu)):return False
        if m>self.m or p>self.p or cpu>self.cpu:return False
        self.m-=m;self.p-=p;self.cpu-=cpu;return True
def demo():
    l=Limite();a=l.reservar(100,2,30);b=l.reservar(180,1,20);c=l.reservar(-1,0,0)
    return {"ok":a,"exceso":b,"negativo":c,"saldo":[l.m,l.p,l.cpu]}
if __name__=="__main__":print(demo())
