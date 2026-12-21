"""Simulación de límites de inicio de proceso, no systemd manager."""
from collections import deque
class Limite:
    def __init__(self,ventana=60,burst=3):self.v=ventana;self.b=burst;self.inicios=deque()
    def aceptar(self,t):
        if self.inicios and t<self.inicios[-1]:return False
        while self.inicios and self.inicios[0]<=t-self.v:self.inicios.popleft()
        if len(self.inicios)>=self.b:return False
        self.inicios.append(t);return True
def demo():
    l=Limite()
    return {"decisiones":[l.aceptar(t) for t in (0,10,20,30,60)],"modelo":True}
if __name__=="__main__":print(demo())
