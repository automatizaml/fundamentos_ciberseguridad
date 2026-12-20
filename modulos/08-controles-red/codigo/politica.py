"""Firewall ordenado, decisión exclusivamente sobre metadatos sintéticos.
No interpreta ni instala reglas nftables, iptables o de otros proveedores.
"""
from dataclasses import dataclass
from ipaddress import ip_address, ip_network

PROTOS = {"tcp", "udp", "icmp", "icmpv6"}
CADENAS = {"input", "output", "forward"}
ACCIONES = {"allow", "deny", "reject"}


@dataclass(frozen=True)
class Paquete:
    src: str
    dst: str
    proto: str
    cadena: str
    dport: int | None = None
    sport: int | None = None

    def __post_init__(self):
        s, d = ip_address(self.src), ip_address(self.dst)
        if s.version != d.version or self.proto not in PROTOS or self.cadena not in CADENAS:
            raise ValueError("familia, protocolo o cadena")
        if (self.proto == "icmp" and s.version != 4) or (self.proto == "icmpv6" and s.version != 6):
            raise ValueError("familia ICMP")
        for p in (self.sport, self.dport):
            if self.proto in {"tcp","udp"}:
                if type(p) is not int or not 1 <= p <= 65535:
                    raise ValueError("puerto")
            elif p is not None:
                raise ValueError("ICMP no tiene puerto")
        object.__setattr__(self,"src",str(s))
        object.__setattr__(self,"dst",str(d))


@dataclass(frozen=True)
class Regla:
    id: str
    cadena: str
    src: str
    dst: str
    proto: str
    accion: str
    puertos: tuple[int,int] | None = None

    def __post_init__(self):
        s,d=ip_network(self.src),ip_network(self.dst)
        if not self.id or self.cadena not in CADENAS or s.version!=d.version:
            raise ValueError("regla")
        if self.proto not in PROTOS | {"any"} or self.accion not in ACCIONES:
            raise ValueError("protocolo/acción")
        if (self.proto=="icmp" and s.version!=4) or (self.proto=="icmpv6" and s.version!=6):
            raise ValueError("familia ICMP")
        if self.puertos is not None:
            if self.proto not in {"tcp","udp"} or len(self.puertos)!=2:
                raise ValueError("puertos solo TCP UDP")
            a,b=self.puertos
            if type(a) is not int or type(b) is not int or not 1<=a<=b<=65535:
                raise ValueError("rango")

    def coincide(self,p):
        return (self.cadena==p.cadena and ip_address(p.src) in ip_network(self.src)
                and ip_address(p.dst) in ip_network(self.dst)
                and self.proto in {"any",p.proto}
                and (self.puertos is None or self.puertos[0]<=p.dport<=self.puertos[1]))


def decidir(p,reglas,default="deny"):
    if default not in ACCIONES or len({r.id for r in reglas})!=len(reglas):
        raise ValueError("política")
    for r in reglas:
        if r.coincide(p):
            return {"accion":r.accion,"regla":r.id}
    return {"accion":default,"regla":"default"}


REGLAS=[
    Regla("web4","input","0.0.0.0/0","192.0.2.10/32","tcp","allow",(443,443)),
    Regla("web6","input","::/0","2001:db8:8::10/128","tcp","allow",(443,443)),
    Regla("gestion","input","10.8.4.0/24","10.8.1.10/32","tcp","allow",(22,22)),
    Regla("app-db","forward","10.8.2.0/24","10.8.3.20/32","tcp","allow",(5432,5432)),
]

if __name__=="__main__":
    for p in (Paquete("198.51.100.4","192.0.2.10","tcp","input",443,51000),
              Paquete("198.51.100.4","192.0.2.10","tcp","input",22,51000),
              Paquete("10.8.2.7","10.8.3.20","tcp","forward",5432,52000),
              Paquete("2001:db8:9::4","2001:db8:8::10","tcp","input",443,51000)):
        print(p, decidir(p,REGLAS))
