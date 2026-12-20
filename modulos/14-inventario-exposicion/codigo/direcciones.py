"""Clasificación explícita y alcance de bind simbólico; no abre sockets."""
from dataclasses import dataclass
from ipaddress import ip_address,ip_network
from enum import Enum

DOCS=tuple(map(ip_network,("192.0.2.0/24","198.51.100.0/24","203.0.113.0/24","2001:db8::/32")))
PRIV=tuple(map(ip_network,("10.0.0.0/8","172.16.0.0/12","192.168.0.0/16")))
ULA=ip_network("fc00::/7")
CGN=ip_network("100.64.0.0/10")


def clase(txt):
    a=ip_address(txt)
    if a.is_unspecified:return "no_es_destino"
    if a.is_loopback:return "loopback"
    if a.is_link_local:return "enlace_local"
    if a.is_multicast:return "multicast"
    if any(a.version==n.version and a in n for n in DOCS):return "documentacion"
    if a.version==4 and any(a in n for n in PRIV):return "rfc1918"
    if a.version==4 and a in CGN:return "compartida_cgn"
    if a.version==6 and a in ULA:return "ula"
    return "otra_no_inferir_alcance"


class Decision(str,Enum):
    SI="si"
    NO="no"
    INDETERMINADO="indeterminado"


@dataclass(frozen=True)
class Bind:
    namespace:str
    direccion:str
    puerto:int
    protocolo:str
    v6only:bool|None=None

    def __post_init__(self):
        a=ip_address(self.direccion)
        if not self.namespace or type(self.puerto) is not int or not 1<=self.puerto<=65535 or self.protocolo not in {"tcp","udp"}:
            raise ValueError("bind inválido")
        if a.version==4 and self.v6only is not None:
            raise ValueError("v6only solo IPv6")


def admite(b,ns,destino,puerto,protocolo):
    """Coincidencia de dirección/puerto solamente; no alcanza red ni verifica firewall."""
    a,d=ip_address(b.direccion),ip_address(destino)
    if any(x.version==6 and x.ipv4_mapped is not None for x in (a,d)):
        return Decision.INDETERMINADO
    if d.is_unspecified or d.is_multicast:
        return Decision.INDETERMINADO
    if (b.namespace,b.puerto,b.protocolo)!=(ns,puerto,protocolo):
        return Decision.NO
    if a.version==d.version:
        if a.version==6 and d.is_link_local:
            return Decision.INDETERMINADO # falta scope id/interfaz
        return Decision.SI if a==d or a.is_unspecified else Decision.NO
    if a.version==6 and a.is_unspecified and d.version==4:
        if b.v6only is None:return Decision.INDETERMINADO
        return Decision.NO if b.v6only else Decision.SI
    return Decision.NO


def demo():
    b=Bind("N1","::",8080,"tcp",None)
    return [clase("192.0.2.10"),clase("127.0.0.1"),admite(b,"N1","192.0.2.10",8080,"tcp").value]


if __name__=="__main__":
    print(demo())
