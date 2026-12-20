"""Estado TCP/UDP simbólico de vida acotada; no implementa conntrack real.
La clave contiene zona, protocolo y extremos; no hay sockets ni tráfico.
"""
from dataclasses import dataclass
from ipaddress import ip_address

@dataclass(frozen=True)
class Flujo:
    zona: str
    proto: str
    src: str
    sport: int
    dst: str
    dport: int

    def __post_init__(self):
        a,b=ip_address(self.src),ip_address(self.dst)
        if not self.zona or self.proto not in {"tcp","udp"} or a.version!=b.version:
            raise ValueError("flujo")
        if any(type(p) is not int or not 1<=p<=65535 for p in (self.sport,self.dport)):
            raise ValueError("puertos")
        object.__setattr__(self,"src",str(a))
        object.__setattr__(self,"dst",str(b))
        if (self.src,self.sport)==(self.dst,self.dport):
            raise ValueError("extremos iguales")

    def reverso(self):
        return Flujo(self.zona,self.proto,self.dst,self.dport,self.src,self.sport)


class Estado:
    def __init__(self,reloj,ttl=30,capacidad=32):
        if type(ttl) is not int or ttl<=0 or type(capacidad) is not int or capacidad<=0:
            raise ValueError("límites")
        self.reloj=reloj
        self.ttl=ttl
        self.capacidad=capacidad
        self.tabla={}
        self.ultimo=None

    def procesar(self,f,evento,permitir_nuevo=False):
        t=self.reloj()
        if type(t) is not int or t<0 or (self.ultimo is not None and t<self.ultimo):
            raise ValueError("reloj")
        if type(permitir_nuevo) is not bool:
            raise ValueError("política")
        self.ultimo=t
        self.tabla={k:v for k,v in self.tabla.items() if t<v[1]}
        k=f if f in self.tabla else f.reverso()
        if k not in self.tabla:
            inicial="SYN" if f.proto=="tcp" else "DATAGRAMA"
            if evento!=inicial or not permitir_nuevo:
                return "denegado_sin_estado"
            if len(self.tabla)>=self.capacidad:
                return "denegado_capacidad"
            self.tabla[f]=("SYN" if f.proto=="tcp" else "UDP",t+self.ttl)
            return "nuevo"
        est,_=self.tabla[k]
        ida=(f==k)
        nuevo=est
        if est=="SYN":
            if ida and evento=="SYN": pass
            elif not ida and evento=="SYNACK": nuevo="SYNACK"
            else: return "denegado_transicion"
        elif est=="SYNACK":
            if not ida and evento=="SYNACK": pass
            elif ida and evento=="ACK": nuevo="EST"
            else: return "denegado_transicion"
        elif est=="EST":
            if evento=="CERRAR":
                del self.tabla[k]
                return "cerrado"
            if evento not in {"ACK","DATOS"}: return "denegado_transicion"
        elif evento!="DATAGRAMA":
            return "denegado_transicion"
        self.tabla[k]=(nuevo,t+self.ttl)
        return "permitido_estado"


if __name__=="__main__":
    t=[0]; s=Estado(lambda:t[0])
    f=Flujo("app","tcp","10.8.2.10",51000,"10.8.3.20",5432)
    for g,ev,perm in [(f,"SYN",True),(f.reverso(),"SYNACK",False),(f,"ACK",False),
                      (f.reverso(),"DATOS",False)]:
        print(ev,s.procesar(g,ev,perm))
    t[0]=30; print("expirado",s.procesar(f.reverso(),"DATOS"))
