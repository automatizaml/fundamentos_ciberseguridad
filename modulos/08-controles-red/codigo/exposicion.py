"""Revisa inventario declarado de listeners/publicaciones, no lee un host ni escanea.
Nunca concluye accesibilidad real ni identifica productos a partir del puerto.
"""
from dataclasses import dataclass
from ipaddress import ip_address,ip_network

@dataclass(frozen=True)
class Servicio:
    nombre: str
    direccion: str
    puerto: int
    proto: str
    publicar: bool

GESTION=ip_network("10.8.4.0/24")
INGRESO={("tcp",443)}


def clasificar(s):
    addr=ip_address(s.direccion)
    if not s.nombre or s.proto not in {"tcp","udp"} or type(s.puerto) is not int or not 1<=s.puerto<=65535 or type(s.publicar) is not bool:
        raise ValueError("inventario")
    if s.publicar and (s.proto,s.puerto) not in INGRESO:
        return "revisar_publicacion_fuera_contrato"
    if addr.is_unspecified:
        return "revisar_wildcard"
    if addr.is_loopback and s.publicar:
        return "revisar_contradiccion"
    if addr.is_loopback:
        return "loopback_declarado"
    if addr in GESTION and not s.publicar:
        return "gestion_declarada"
    return "revisar_ruta_y_politica"


if __name__=="__main__":
    for s in (Servicio("db","::",5432,"tcp",True),
              Servicio("proxy","0.0.0.0",443,"tcp",True),
              Servicio("api","127.0.0.1",8000,"tcp",False),
              Servicio("ssh","10.8.4.10",22,"tcp",False)):
        print(s.nombre,clasificar(s))
