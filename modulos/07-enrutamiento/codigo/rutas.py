"""Selección didáctica de rutas IPv4/IPv6 (offline). No consulta kernel."""
from dataclasses import dataclass
import ipaddress as ip


@dataclass(frozen=True)
class Ruta:
    prefijo: str
    interfaz: str
    via: str | None = None
    metrica: int = 0
    tipo: str = "unicast"

    def __post_init__(self):
        red=ip.ip_network(self.prefijo, strict=True)
        if not self.interfaz or type(self.metrica) is not int or self.metrica<0:
            raise ValueError("interfaz/métrica inválida")
        if self.tipo not in ("unicast","blackhole","unreachable"):
            raise ValueError("tipo no soportado")
        if self.via is not None and (ip.ip_address(self.via).version!=red.version or self.tipo!="unicast"):
            raise ValueError("siguiente salto incompatible")

    @property
    def red(self): return ip.ip_network(self.prefijo)


def elegir(destino, rutas):
    d=ip.ip_address(destino)
    candidatas=[r for r in rutas if r.red.version==d.version and d in r.red]
    if not candidatas: return []
    longitud=max(r.red.prefixlen for r in candidatas)
    candidatas=[r for r in candidatas if r.red.prefixlen==longitud]
    mejor=min(r.metrica for r in candidatas)
    # No decide hash ECMP, devuelve todas iguales y deduplica.
    return list(dict.fromkeys(r for r in candidatas if r.metrica==mejor))


def lookup(destino, rutas):
    candidatas=elegir(destino,rutas)
    if not candidatas: return {"estado":"sin_ruta"}
    if len(candidatas)>1:
        return {"estado":"empate","prefijo":str(candidatas[0].red),"candidatas":[r.interfaz for r in candidatas]}
    r=candidatas[0]
    if r.tipo!="unicast": return {"estado":r.tipo,"prefijo":str(r.red)}
    return {"estado":"unicast","prefijo":str(r.red),"interfaz":r.interfaz,
            "siguiente_salto":r.via or str(ip.ip_address(destino)),"metrica":r.metrica}


TABLA=[
    Ruta("0.0.0.0/0","wan","192.0.2.1",100),
    Ruta("192.0.2.0/24","wan"),
    Ruta("198.51.100.0/24","lan","192.0.2.2",5),
    Ruta("198.51.100.64/26","vpn","192.0.2.3",99),
    Ruta("198.51.100.70/32","descartar",tipo="blackhole"),
    Ruta("2001:db8:7::/64","v6"),
    Ruta("::/0","v6","fe80::1",100),
]


if __name__=="__main__":
    for d in ("198.51.100.70","198.51.100.71","198.51.100.10","203.0.113.8","2001:db8:7::5"):
        print(d,lookup(d,TABLA))
