"""Inventario simplificado de mapeos bridge NAT declarados. No Docker real."""
from dataclasses import dataclass
from ipaddress import ip_address


@dataclass(frozen=True)
class Publicacion:
    host:str
    servicio:str
    protocolo:str
    ip_host:str|None
    puerto_host:int|None
    puerto_interno:int
    modo:str="nat"

    def __post_init__(self):
        if self.protocolo not in {"tcp","udp"} or not self.host or not self.servicio:
            raise ValueError("publicación inválida")
        if type(self.puerto_interno) is not int or not 1<=self.puerto_interno<=65535:
            raise ValueError("puerto interno")
        if self.puerto_host is not None and (type(self.puerto_host) is not int or not 1<=self.puerto_host<=65535):
            raise ValueError("puerto host")
        if self.ip_host is not None:ip_address(self.ip_host)


def clasificar(p):
    if p.modo!="nat":return "modo_fuera_del_modelo"
    if p.puerto_host is None:return "publicacion_no_confirmada"
    if p.ip_host is None:return "bind_default_indeterminado"
    a=ip_address(p.ip_host)
    if a.is_loopback:return "intencion_loopback"
    if a.is_unspecified:return "intencion_todas_interfaces"
    return "intencion_interfaz_especifica"


def solapamiento(a,b):
    if (a.host,a.protocolo,a.puerto_host)!=(b.host,b.protocolo,b.puerto_host):return "no"
    if a.modo!="nat" or b.modo!="nat" or a.puerto_host is None or a.ip_host is None or b.ip_host is None:
        return "indeterminado"
    x,y=ip_address(a.ip_host),ip_address(b.ip_host)
    if x.version!=y.version:
        return "indeterminado" if x.is_unspecified or y.is_unspecified else "no"
    return "posible" if x==y or x.is_unspecified or y.is_unspecified else "no"


def demo():
    a=Publicacion("H1","api","tcp","127.0.0.1",8080,8000)
    b=Publicacion("H1","proxy","tcp","0.0.0.0",8080,80)
    return clasificar(a),clasificar(b),solapamiento(a,b)


if __name__=="__main__":
    print(demo())
