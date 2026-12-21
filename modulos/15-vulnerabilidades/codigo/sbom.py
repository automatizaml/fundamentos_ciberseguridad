"""Contraste de SBOM/build/runtime mediante identificadores ficticios."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Componente:
    ref:str
    version:str|None
    digest:str|None
@dataclass(frozen=True)
class Evidencia:
    build:str
    componentes:tuple[Componente,...]
    completa:bool
    id:str
def comparar(a,b):
    if not a.id or not b.id or a.build!=b.build:return {"estado":"no_comparable"}
    def idx(e):
        d={x.ref:x for x in e.componentes}
        if len(d)!=len(e.componentes):raise ValueError("referencia duplicada")
        return d
    x,y=idx(a),idx(b)
    keys=x.keys()&y.keys()
    return {"estado":"comparable","version_distinta":tuple(sorted(k for k in keys if x[k].version and y[k].version and x[k].version!=y[k].version)),
       "digests_distintos":tuple(sorted(k for k in keys if x[k].digest and y[k].digest and x[k].digest!=y[k].digest)),
       "sin_metadato":tuple(sorted(k for k in keys if not all((x[k].version,y[k].version,x[k].digest,y[k].digest)))),
       "ausente_runtime":tuple(sorted(x.keys()-y.keys())) if b.completa else None,
       "adicional_runtime":tuple(sorted(y.keys()-x.keys())) if a.completa else None}
def ejemplo():
    return Evidencia("B1",(Componente("lib-a","1.0.0","hashA"),Componente("lib-b","2.0.0","hashB")),True,"E1"),Evidencia("B1",(Componente("lib-a","1.1.0","hashC"),),False,"E2")
def demo():return comparar(*ejemplo())
if __name__=="__main__":print(demo())
