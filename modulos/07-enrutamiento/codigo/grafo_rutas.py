"""Dijkstra y rutas de costo mínimo sobre topología sintética, no OSPF/BGP real."""
import heapq


def camino(grafo,origen,destino):
    if origen not in grafo or destino not in grafo: raise ValueError("nodo ausente")
    for u,vecinos in grafo.items():
        for v,peso in vecinos.items():
            if v not in grafo or type(peso) is not int or peso<=0: raise ValueError("enlace inválido")
    cola=[(0,(origen,),origen)];dist={}
    while cola:
        coste,ruta,u=heapq.heappop(cola)
        if u in dist: continue
        dist[u]=coste
        if u==destino: return {"costo":coste,"camino":list(ruta)}
        for v,p in grafo[u].items():
            if v not in dist: heapq.heappush(cola,(coste+p,ruta+(v,),v))
    return None


G={"R1":{"R2":10,"R3":35},"R2":{"R1":10,"R3":10},"R3":{"R1":35,"R2":10,"R4":5},"R4":{"R3":5}}


if __name__=="__main__":
    print(camino(G,"R1","R4"))
    cambio={k:v.copy() for k,v in G.items()};del cambio["R2"]["R3"];del cambio["R3"]["R2"]
    print(camino(cambio,"R1","R4"))
