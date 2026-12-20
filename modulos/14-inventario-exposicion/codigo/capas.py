"""Evaluación triestado de un camino de control previamente descrito."""
from dataclasses import dataclass
from enum import Enum


class Estado(str,Enum):
    PERMITE="permite"
    DENIEGA="deniega"
    DESCONOCIDO="desconocido"


CAPAS=("ruta","perimetro","host","traduccion","bind")


@dataclass(frozen=True)
class Capa:
    nombre:str
    estado:Estado
    evidencia:str|None
    vigente:bool


def alcance_l4(capas):
    if len({c.nombre for c in capas})!=len(capas) or any(c.nombre not in CAPAS for c in capas):
        raise ValueError("capas inválidas")
    d={c.nombre:c for c in capas}
    estados={}
    for nombre in CAPAS:
        c=d.get(nombre)
        estados[nombre]=c.estado if c and isinstance(c.estado,Estado) and c.vigente and c.evidencia else Estado.DESCONOCIDO
    if Estado.DENIEGA in estados.values():s=Estado.DENIEGA
    elif Estado.DESCONOCIDO in estados.values():s=Estado.DESCONOCIDO
    else:s=Estado.PERMITE
    return s,estados


def evaluar(capas,app):
    s,e=alcance_l4(capas)
    # No confundir autenticación con exposición de transporte.
    a=app if isinstance(app,Estado) else Estado.DESCONOCIDO
    return {"l4":s.value,"aplicacion":a.value,"capas":{k:v.value for k,v in e.items()}}


def ejemplo():
    return [Capa(n,Estado.PERMITE,f"E{i}",True) for i,n in enumerate(CAPAS,1)]


def demo():
    return evaluar(ejemplo(),Estado.DENIEGA)


if __name__=="__main__":
    print(demo())
