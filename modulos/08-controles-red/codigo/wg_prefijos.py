"""Modelo de cryptokey routing: peers ficticios sin claves, sin cifrado/túnel.
AllowedIPs se decide por prefijo más específico, duplicados exactos rechazados.
"""
from dataclasses import dataclass
from ipaddress import ip_address,ip_network

@dataclass(frozen=True)
class Peer:
    nombre: str
    ips: tuple[str,...]


def seleccionar(ip,peers):
    addr=ip_address(ip); candidatos=[]; vistos=set()
    if len({p.nombre for p in peers})!=len(peers):
        raise ValueError("peer duplicado")
    for p in peers:
        if not p.nombre:
            raise ValueError("peer")
        for pref in p.ips:
            net=ip_network(pref)
            if net in vistos:
                raise ValueError("prefijo duplicado")
            vistos.add(net)
            if addr in net:
                candidatos.append((net.prefixlen,p.nombre))
    return max(candidatos)[1] if candidatos else None


def acepta_origen(peer,ip,peers):
    # Supone identidad ya autenticada fuera del modelo.
    return peer is not None and seleccionar(ip,peers)==peer

PEERS=[
    Peer("sede",("10.8.0.0/16","2001:db8:8::/48")),
    Peer("gestion",("10.8.4.0/24","2001:db8:8:4::/64")),
]

if __name__=="__main__":
    for ip in ("10.8.2.10","10.8.4.7","2001:db8:8:4::7","203.0.113.7"):
        print(ip,seleccionar(ip,PEERS))
    print("origen sede/gestión:",acepta_origen("sede","10.8.4.7",PEERS))
