"""Relaciones de dependencia para impacto de cambios y continuidad, no rutas de ataque."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Nodo:
    id:str
    dueño:str
    esencial:bool


def impacto(nodos,aristas,cambio):
    # Arista consumidor -> proveedor; BFS inverso, tolera ciclos.
    ids={n.id:n for n in nodos}
    if len(ids)!=len(nodos) or cambio not in ids:raise ValueError("inventario inválido")
    if len(set(aristas))!=len(aristas) or any(a not in ids or b not in ids for a,b in aristas):
        raise ValueError("aristas inválidas")
    inverso={n:set() for n in ids}
    for a,b in aristas:inverso[b].add(a)
    vistos={cambio};pend=[cambio]
    while pend:
        x=pend.pop()
        for a in inverso[x]-vistos:
            vistos.add(a);pend.append(a)
    afectados=vistos-{cambio}
    return {"consumidores":tuple(sorted(afectados)),
            "esenciales":tuple(sorted(i for i in afectados if ids[i].esencial)),
            "dueños":tuple(sorted({ids[i].dueño for i in afectados}))}


def demo():
    n=[Nodo("portal","app",True),Nodo("api","app",True),Nodo("bd","datos",False)]
    return impacto(n,[("portal","api"),("api","bd")],"bd")


if __name__=="__main__":
    print(demo())
