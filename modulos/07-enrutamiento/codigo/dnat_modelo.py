"""Publicación ficticia y decisión declarativa: traducción NO implica autorización."""
from dataclasses import dataclass
from nat_estado import Flujo,ipv4,puerto
import ipaddress as ip


@dataclass(frozen=True)
class Publicacion:
    proto:str; externa:str; puerto_externo:int; interna:str; puerto_interno:int
    origenes:tuple[str,...]
    def __post_init__(self):
        if self.proto not in ("TCP","UDP"): raise ValueError("protocolo")
        object.__setattr__(self,"externa",ipv4(self.externa));object.__setattr__(self,"interna",ipv4(self.interna))
        puerto(self.puerto_externo);puerto(self.puerto_interno)
        if any(ip.ip_network(a).version!=4 for a in self.origenes): raise ValueError("solo v4")


def decidir(f,publicaciones):
    matches=[r for r in publicaciones if (f.proto,f.destino,f.dport)==(r.proto,r.externa,r.puerto_externo)]
    if len(matches)>1: raise ValueError("publicación ambigua")
    if not matches: return {"estado":"sin_publicacion"}
    r=matches[0];src=ip.ip_address(f.origen)
    traducido=Flujo(f.proto,f.origen,f.sport,r.interna,r.puerto_interno)
    # Selección explícita en modelo, no firewall real.
    permitido=any(src in ip.ip_network(a) for a in r.origenes)
    return {"estado":"permitido_modelo" if permitido else "denegado_modelo","tupla_traducida":traducido}


REGLAS=[Publicacion("TCP","192.0.2.5",443,"10.7.2.20",8443,("198.51.100.0/24",))]


if __name__=="__main__":
    for origen,dport in [("198.51.100.10",443),("203.0.113.10",443),("198.51.100.10",5432)]:
        print(decidir(Flujo("TCP",origen,51000,"192.0.2.5",dport),REGLAS))
