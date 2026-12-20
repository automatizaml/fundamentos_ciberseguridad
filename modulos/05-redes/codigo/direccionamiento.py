"""Cálculos de direccionamiento; no consulta ni configura interfaces."""
import ipaddress as ip
import json


def describir(texto: str) -> dict:
    if type(texto) is not str or "/" not in texto or "%" in texto or len(texto) > 64:
        raise ValueError("se exige dirección de interfaz con prefijo sin zona")
    interfaz = ip.ip_interface(texto)
    red = interfaz.network
    r = {"version": red.version, "direccion": str(interfaz.ip),
         "red": str(red), "prefijo": red.prefixlen, "total": red.num_addresses}
    if red.version == 4:
        r["mascara"] = str(red.netmask)
        r["ultima"] = str(red.broadcast_address)
        if red.prefixlen <= 30:
            r["hosts_convencionales"] = red.num_addresses - 2
        else:
            # /31 punto a punto; /32 dirección individual. No asigna interfaces.
            r["hosts_convencionales"] = None
    else:
        r["ultima"] = str(red[-1])  # IPv6 no tiene broadcast.
    return r


def en_prefijo(origen: str, destino: str) -> bool:
    # Solo pertenencia matemática al prefijo del origen, no tabla real de rutas.
    if type(origen) is not str or type(destino) is not str or "/" not in origen or "%" in destino or "%" in origen:
        raise ValueError("zonas de interfaz fuera del modelo")
    a = ip.ip_interface(origen)
    b = ip.ip_address(destino)
    if a.version != b.version:
        raise ValueError("familias diferentes")
    return b in a.network


def solapamientos(prefijos: list[str]) -> list[tuple[str, str]]:
    if type(prefijos) is not list or len(prefijos) > 64:
        raise ValueError("lista de hasta 64 prefijos")
    if any(type(p) is not str or "/" not in p or "%" in p or len(p) > 64 for p in prefijos):
        raise ValueError("prefijos explícitos sin zona")
    redes = [ip.ip_network(p, strict=True) for p in prefijos]
    return [(str(a), str(b)) for i, a in enumerate(redes) for b in redes[i+1:]
            if a.version == b.version and a.overlaps(b)]


if __name__ == "__main__":
    for ejemplo in ("192.0.2.77/26", "2001:db8:5:10::25/64"):
        print(json.dumps(describir(ejemplo), ensure_ascii=False))
    print("Mismo prefijo:", en_prefijo("192.0.2.77/26", "192.0.2.100"))
    print("Solapamientos:", solapamientos(["192.0.2.0/25", "192.0.2.64/26", "198.51.100.0/24"]))
