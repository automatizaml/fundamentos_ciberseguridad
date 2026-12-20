"""Mapa de flujos y controles esperados; no calcula rutas de ataque."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Nodo:
    nombre: str
    zona: str


@dataclass(frozen=True)
class Flujo:
    id: str
    origen: str
    destino: str
    clase: str
    controles: frozenset[str]


def revisar(nodos, flujos):
    por_id = {n.nombre: n for n in nodos}
    if len(por_id) != len(nodos) or len({f.id for f in flujos}) != len(flujos):
        raise ValueError("identidad duplicada")
    salida = {}
    for f in flujos:
        if f.origen not in por_id or f.destino not in por_id:
            raise ValueError("extremo desconocido")
        if f.clase not in {"publico", "interno", "reservado"}:
            raise ValueError("clase desconocida")
        cruza = por_id[f.origen].zona != por_id[f.destino].zona
        requiere = {"registro", "autorizacion"} if cruza else set()
        if f.clase == "reservado":
            requiere |= {"integridad", "confidencialidad"}
        salida[f.id] = {"cruza": cruza, "faltan": sorted(requiere - f.controles)}
    return salida


def ejemplo():
    nodos = [Nodo("cliente-ficticio", "externa"), Nodo("portal-lab", "app"),
             Nodo("bd-lab", "datos")]
    flujos = [Flujo("F1", "cliente-ficticio", "portal-lab", "reservado",
                   frozenset({"registro", "autorizacion", "confidencialidad"})),
              Flujo("F2", "portal-lab", "bd-lab", "reservado",
                   frozenset({"registro", "autorizacion", "integridad", "confidencialidad"}))]
    return revisar(nodos, flujos)


if __name__ == "__main__":
    print(ejemplo())
