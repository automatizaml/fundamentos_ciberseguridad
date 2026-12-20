"""Decodifica cabeceras Ethernet II sintéticas: un tag 802.1Q opcional."""
import struct

TIPOS = {0x0800: "IPv4", 0x0806: "ARP", 0x86DD: "IPv6"}
TPID = 0x8100


def mac_texto(b: bytes) -> str:
    if len(b) != 6:
        raise ValueError("MAC debe ocupar seis bytes")
    return ":".join(f"{x:02x}" for x in b)


def cabecera(trama: bytes) -> dict:
    # Captura sin FCS, sin preámbulo; límites didácticos, no admite jumbo/QinQ.
    if type(trama) is not bytes or not 14 <= len(trama) <= 1518:
        raise ValueError("trama/captura fuera de límite")
    destino, origen, tipo = struct.unpack_from("!6s6sH", trama)
    offset = 14
    vlan = None
    pcp = None
    dei = None
    if tipo == TPID:
        if len(trama) < 18:
            raise ValueError("etiqueta incompleta")
        tci, tipo = struct.unpack_from("!HH", trama, 14)
        vlan = tci & 0x0FFF
        pcp = (tci >> 13) & 7
        dei = (tci >> 12) & 1
        offset = 18
        if vlan == 4095:
            raise ValueError("VID reservado")
    if tipo < 0x0600 or tipo in {TPID, 0x88A8}:
        raise ValueError("solo Ethernet II con cero o un tag 802.1Q")
    return {"destino": mac_texto(destino), "origen": mac_texto(origen),
            "ethertype": f"0x{tipo:04x}", "protocolo": TIPOS.get(tipo, "otro"),
            "vid": vlan, "pcp": pcp, "dei": dei, "offset_carga": offset}


if __name__ == "__main__":
    # Solo bytes en memoria: destino, origen, TPID, TCI (VLAN 20), EtherType IPv4.
    b = bytes.fromhex("020000000002020000000001810000140800")
    print(cabecera(b))
