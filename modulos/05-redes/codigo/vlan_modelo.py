"""Modelo de segmentación de switch: tabla estática, sin aprendizaje ni red real."""
PUERTOS = {
    "p1": ("acceso", {10}),
    "p2": ("acceso", {10}),
    "p3": ("acceso", {20}),
    "p4": ("troncal", {10, 20}),
}
TABLA = {(10, "portal"): "p2", (20, "datos"): "p3"}


def reenviar(entrada: str, vid: int | None, destino: str) -> dict:
    if entrada not in PUERTOS:
        raise ValueError("puerto desconocido")
    modo, permitidas = PUERTOS[entrada]
    if vid is not None and (type(vid) is not int or not 1 <= vid <= 4094):
        raise ValueError("VID inválido")
    if modo == "acceso":
        if vid is not None:
            return {"estado": "rechazado", "motivo": "tag en acceso según política del modelo", "salidas": []}
        vlan = next(iter(permitidas))
    else:
        if vid not in permitidas:
            return {"estado": "rechazado", "motivo": "VLAN no permitida en troncal", "salidas": []}
        vlan = vid
    # Destino simbólico, no dirección MAC. Broadcast/desconocido: replicación solo dentro de la VLAN.
    conocido = TABLA.get((vlan, destino))
    candidatos = [conocido] if conocido else list(PUERTOS)
    salidas = [{"puerto": p, "vid": vlan if PUERTOS[p][0] == "troncal" else None}
               for p in candidatos if p != entrada and vlan in PUERTOS[p][1]]
    return {"estado": "aceptado", "vlan": vlan, "salidas": salidas}


if __name__ == "__main__":
    for caso in [("p1", None, "portal"), ("p1", None, "difusion"),
                 ("p3", None, "difusion"), ("p4", 30, "portal")]:
        print(caso, reenviar(*caso))
