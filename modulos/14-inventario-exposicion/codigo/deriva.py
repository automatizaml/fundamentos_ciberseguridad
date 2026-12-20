"""Comparación de inventarios con cobertura explícita y versión por snapshot."""
from dataclasses import dataclass


@dataclass(frozen=True,order=True)
class Entrada:
    asset:str
    namespace:str
    servicio:str
    perfil:str


@dataclass(frozen=True)
class Snapshot:
    revision:str
    entradas:tuple[Entrada,...]
    cobertura:frozenset[str] # assets examinados de forma completa para este perfil


def indexar(s):
    d={(e.asset,e.namespace,e.servicio):e.perfil for e in s.entradas}
    if len(d)!=len(s.entradas) or not s.revision or any(not all((e.asset,e.namespace,e.servicio,e.perfil)) for e in s.entradas):
        raise ValueError("snapshot inválido")
    return d


def comparar(a,b):
    if a.revision==b.revision:raise ValueError("revisión repetida")
    x,y=indexar(a),indexar(b)
    return {"nuevos":tuple(sorted(k for k in y.keys()-x.keys() if k[0] in a.cobertura)),
            "previo_desconocido":tuple(sorted(k for k in y.keys()-x.keys() if k[0] not in a.cobertura)),
            "retirados_observados":tuple(sorted(k for k in x.keys()-y.keys() if k[0] in b.cobertura)),
            "actual_desconocido":tuple(sorted(k for k in x.keys()-y.keys() if k[0] not in b.cobertura)),
            "cambiados":tuple(sorted(k for k in x.keys()&y.keys() if x[k]!=y[k])),
            "iguales":tuple(sorted(k for k in x.keys()&y.keys() if x[k]==y[k]))}


def ejemplo():
    a=Snapshot("S1",(Entrada("VM1","HOST","api","loopback"),
                    Entrada("VM2","HOST","bd","privada")),frozenset({"VM1","VM2"}))
    b=Snapshot("S2",(Entrada("VM1","HOST","api","interfaz_especifica"),
                    Entrada("VM1","HOST","proxy","gestion")),frozenset({"VM1"}))
    return a,b


def demo():
    return comparar(*ejemplo())


if __name__=="__main__":
    print(demo())
