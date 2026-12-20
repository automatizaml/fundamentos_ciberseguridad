"""NAT44/NAPT simbólico, sin sockets ni R/W de reglas reales. Reloj inyectado."""
from dataclasses import dataclass
import ipaddress as ip


def ipv4(x): return str(ip.IPv4Address(x))
def puerto(p):
    if type(p) is not int or not 1<=p<=65535: raise ValueError("puerto")
    return p


@dataclass(frozen=True)
class Flujo:
    proto:str
    origen:str
    sport:int
    destino:str
    dport:int
    def __post_init__(self):
        if self.proto not in ("TCP","UDP"): raise ValueError("protocolo")
        object.__setattr__(self,"origen",ipv4(self.origen))
        object.__setattr__(self,"destino",ipv4(self.destino))
        puerto(self.sport);puerto(self.dport)


class NAT:
    """Asignación por flujo 5-tupla, retorno dependiente del peer exacto.
    Temporizador común puramente didáctico, no replica comportamiento normativo/kernel.
    """
    def __init__(self,publica,reloj,puertos=(40000,40001,40002),ttl=30):
        self.publica=ipv4(publica);self.reloj=reloj;self.ttl=ttl
        if type(ttl) is not int or ttl<=0 or not 1<=len(puertos)<=1024 or len(set(puertos))!=len(puertos):
            raise ValueError("capacidad")
        self.puertos=tuple(puerto(p) for p in puertos);self.tabla={}
    def purgar(self):
        ahora=self.reloj()
        self.tabla={f:(p,v) for f,(p,v) in self.tabla.items() if ahora<v}
    def salida(self,f):
        self.purgar()
        if f in self.tabla: p=self.tabla[f][0]
        else:
            usados={p for k,(p,v) in self.tabla.items() if k.proto==f.proto}
            libres=[p for p in self.puertos if p not in usados]
            if not libres: raise RuntimeError("pool agotado")
            p=libres[0]
        self.tabla[f]=(p,self.reloj()+self.ttl)
        return Flujo(f.proto,self.publica,p,f.destino,f.dport)
    def retorno(self,f):
        self.purgar()
        if f.destino!=self.publica: return None
        for original,(p,v) in self.tabla.items():
            if (f.proto,f.dport,f.origen,f.sport)==(original.proto,p,original.destino,original.dport):
                self.tabla[original]=(p,self.reloj()+self.ttl)
                return Flujo(f.proto,f.origen,f.sport,original.origen,original.sport)
        return None


if __name__=="__main__":
    t=[0];n=NAT("192.0.2.5",lambda:t[0])
    a=Flujo("TCP","10.7.1.10",53000,"203.0.113.20",443)
    b=Flujo("TCP","10.7.1.11",53000,"203.0.113.20",443)
    for x in (a,b):
        r=n.salida(x);print("original",x,"traducido",r)
        print("retorno",n.retorno(Flujo(r.proto,r.destino,r.dport,r.origen,r.sport)))
    t[0]=30;print("tras expiración",n.retorno(Flujo("TCP","203.0.113.20",443,"192.0.2.5",40000)))
