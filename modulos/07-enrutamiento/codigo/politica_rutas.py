"""Modelo de RPDB: reglas ordenadas por prioridad (sin llamadas de red)."""
from dataclasses import dataclass
import ipaddress as ip
from rutas import Ruta, lookup


@dataclass(frozen=True)
class Regla:
    prioridad: int
    tabla: str
    origen: str | None = None
    destino: str | None = None
    marca: int | None = None

    def coincide(self,src,dst,marca):
        return ((self.origen is None or src in ip.ip_network(self.origen))
                and (self.destino is None or dst in ip.ip_network(self.destino))
                and (self.marca is None or self.marca==marca))


def resolver(origen,destino,marca,reglas,tablas):
    src,dst=ip.ip_address(origen),ip.ip_address(destino)
    if src.version!=dst.version: raise ValueError("familias distintas")
    if len({r.prioridad for r in reglas})!=len(reglas): raise ValueError("prioridad duplicada")
    pasos=[]
    for r in sorted(reglas,key=lambda r:r.prioridad):
        if not r.coincide(src,dst,marca): continue
        if r.tabla not in tablas: raise ValueError("tabla inexistente")
        res=lookup(dst,tablas[r.tabla])
        pasos.append((r.prioridad,r.tabla,res["estado"]))
        if res["estado"]!="sin_ruta": return {**res,"tabla":r.tabla,"pasos":pasos}
    return {"estado":"sin_ruta","pasos":pasos}


TABLAS={
    "especial":[Ruta("203.0.113.0/24","wan2","192.0.2.2")],
    "principal":[Ruta("0.0.0.0/0","wan1","192.0.2.1")],
    "restriccion":[Ruta("0.0.0.0/0","sin_salida",tipo="unreachable")]
}
REGLAS=[Regla(50,"restriccion",marca=7),Regla(100,"especial",origen="10.7.2.0/24"),Regla(1000,"principal")]


if __name__=="__main__":
    for src,dst,m in [("10.7.2.8","203.0.113.3",0),("10.7.2.8","198.51.100.5",0),("10.7.1.8","203.0.113.3",7)]:
        print(src,dst,m,resolver(src,dst,m,REGLAS,TABLAS))
