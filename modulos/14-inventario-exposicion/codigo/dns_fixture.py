"""Resuelve relaciones de una zona ficticia .test en memoria, nunca DNS real."""
from dataclasses import dataclass
from ipaddress import ip_address
import re

NOMBRE=re.compile(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+test\.?\Z")


def normalizar(n):
    if not isinstance(n,str) or not NOMBRE.fullmatch(n.lower()) or len(n.rstrip("."))>253:
        raise ValueError("solo nombres .test de fixture")
    return n.lower().rstrip(".")+"."


@dataclass(frozen=True)
class Registro:
    nombre:str
    tipo:str
    valor:str
    ttl:int
    tomado:int


def resolver(registros,nombre,ahora,familia="A"):
    if familia not in {"A","AAAA"} or type(ahora) is not int or ahora<0:
        raise ValueError("consulta fixture inválida")
    rr={}
    for r in registros:
        n=normalizar(r.nombre)
        if r.tipo not in {"A","AAAA","CNAME"} or type(r.ttl) is not int or r.ttl<0 or type(r.tomado) is not int or not 0<=r.tomado<=ahora:
            raise ValueError("registro inválido")
        if r.tipo=="CNAME":v=normalizar(r.valor)
        else:
            a=ip_address(r.valor)
            if a.version!=(4 if r.tipo=="A" else 6):raise ValueError("familia")
            v=str(a)
        rr.setdefault(n,[]).append((r.tipo,v,ahora-r.tomado<r.ttl))
    n=normalizar(nombre); vistos=set()
    for _ in range(8):
        if n in vistos:return "ciclo",()
        vistos.add(n)
        filas=rr.get(n,[])
        vig=[(tipo,v) for tipo,v,ok in filas if ok]
        if not vig:return ("vencido" if filas else "sin_dato"),()
        cn={v for t,v in vig if t=="CNAME"}
        otros={(t,v) for t,v in vig if t!="CNAME"}
        if len(cn)>1 or (cn and otros):return "conflicto",()
        if cn:n=next(iter(cn));continue
        vals=tuple(sorted(v for t,v in otros if t==familia))
        return ("conocido" if vals else ("vencido_familia" if any(t==familia for t,_,_ in filas) else "sin_dato_familia")),vals
    return "limite",()


def ejemplo():
    return [Registro("portal.lab.test","CNAME","edge.lab.test",60,0),
            Registro("edge.lab.test","A","192.0.2.10",60,0),
            Registro("edge.lab.test","AAAA","2001:db8::10",30,0)]


def demo():
    r=ejemplo()
    return resolver(r,"portal.lab.test",20,"A"),resolver(r,"portal.lab.test",40,"AAAA"),resolver(r,"portal.lab.test",60,"A")


if __name__=="__main__":
    print(demo())
