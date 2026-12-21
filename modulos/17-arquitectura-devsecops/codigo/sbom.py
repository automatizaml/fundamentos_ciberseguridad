"""Inventario simplificado y dependencias transitivas; no esquema SPDX/CycloneDX."""
from sca import LOCK,validar
GRAFO={"app":("lab-util",),"lab-util":("lab-parser",),"lab-parser":()}
def construir(lock,grafo):
    if validar(lock):raise ValueError("lock")
    if set(grafo)!={"app",*lock}:raise ValueError("nodos")
    for origen,destinos in grafo.items():
        if len(set(destinos))!=len(destinos) or any(d not in lock or d==origen for d in destinos):raise ValueError("arista")
    visto=set();pila=["app"]
    while pila:
        n=pila.pop()
        if n in visto:continue
        visto.add(n);pila.extend(grafo[n])
    if visto!={"app",*lock}:raise ValueError("componente desconectado")
    return {"componentes":[{"nombre":k,**lock[k]} for k in sorted(lock)],
            "dependencias":[{"de":k,"a":sorted(grafo[k])} for k in sorted(grafo)]}
def conciliar(inventario,lock,grafo):return inventario==construir(lock,grafo)
def ejemplo():return {"componentes":len(construir(LOCK,GRAFO)["componentes"]),
                       "integridad":conciliar(construir(LOCK,GRAFO),LOCK,GRAFO)}
if __name__=="__main__":print(ejemplo())
