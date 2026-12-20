"""Inventario de rutas exactas declaradas; no parser Nginx ni proxy real."""
from dataclasses import dataclass
from dns_fixture import normalizar


@dataclass(frozen=True)
class Ruta:
    id:str
    host:str
    prefijo:str
    metodo:str
    servicio:str
    zona:str
    autenticacion_declarada:bool


def revisar(rutas,servicios):
    ids=set(); claves=set(); salida={}
    for r in rutas:
        host=normalizar(r.host)
        clave=(host,r.prefijo,r.metodo)
        if r.id in ids or clave in claves:
            raise ValueError("ruta duplicada")
        ids.add(r.id);claves.add(clave)
        if (not r.prefijo.startswith("/") or ".." in r.prefijo or "%" in r.prefijo
                or r.metodo not in {"GET","POST"} or r.zona not in {"publica-sim","interna","gestion"}):
            raise ValueError("perfil de ruta inválido")
        faltan=[]
        if r.servicio not in servicios:faltan.append("servicio_no_inventariado")
        if r.zona=="gestion" and not r.autenticacion_declarada:faltan.append("autenticacion_no_declarada")
        salida[r.id]=faltan
    return salida


def demo():
    return revisar([Ruta("R1","portal.lab.test","/estado","GET","api","publica-sim",True),
                    Ruta("R2","portal.lab.test","/gestion","GET","admin","gestion",False)],{"api"})


if __name__=="__main__":
    print(demo())
