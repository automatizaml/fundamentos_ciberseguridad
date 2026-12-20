"""Genera un PCAP clásico de cuatro tramas artificiales. Jamás las transmite."""
import ipaddress as ip
from pathlib import Path
import struct

M1 = bytes.fromhex("020000000001")
M2 = bytes.fromhex("020000000002")
A4 = ip.IPv4Address("192.0.2.10").packed
B4 = ip.IPv4Address("192.0.2.11").packed
A6 = ip.IPv6Address("2001:db8:5::10").packed
B6 = ip.IPv6Address("2001:db8:5::11").packed


def checksum(datos: bytes) -> int:
    if len(datos) % 2:
        datos += b"\x00"
    total = sum(struct.unpack(f"!{len(datos)//2}H", datos))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return (~total) & 0xFFFF


def eth(origen: bytes, destino: bytes, tipo: int, carga: bytes, vid=None) -> bytes:
    h = destino + origen
    if vid is not None:
        h += struct.pack("!HH", 0x8100, vid)
    h += struct.pack("!H", tipo)
    # Padding de muestra; no se incluye FCS, preámbulo ni intervalo entre tramas.
    return (h + carga).ljust(64 if vid is not None else 60, b"\x00")


def arp(op: int) -> bytes:
    if op == 1:
        carga = struct.pack("!HHBBH6s4s6s4s", 1, 0x0800, 6, 4, 1, M1, A4, b"\x00"*6, B4)
        return eth(M1, b"\xff"*6, 0x0806, carga)
    if op == 2:
        carga = struct.pack("!HHBBH6s4s6s4s", 1, 0x0800, 6, 4, 2, M2, B4, M1, A4)
        return eth(M2, M1, 0x0806, carga)
    raise ValueError("operación no soportada")


def udp(carga: bytes, src: bytes, dst: bytes, version: int) -> bytes:
    largo = 8 + len(carga)
    h = struct.pack("!HHHH", 49152, 49153, largo, 0)
    if version == 4:
        pseudo = src + dst + struct.pack("!BBH", 0, 17, largo)
    elif version == 6:
        pseudo = src + dst + struct.pack("!I3xB", largo, 17)
    else:
        raise ValueError("familia no soportada")
    c = checksum(pseudo + h + carga) or 0xFFFF
    return struct.pack("!HHHH", 49152, 49153, largo, c) + carga


def ipv4() -> bytes:
    u = udp(b"SAD-IPv4", A4, B4, 4)
    h = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20+len(u), 1, 0, 64, 17, 0, A4, B4)
    h = h[:10] + struct.pack("!H", checksum(h)) + h[12:]
    return eth(M1, M2, 0x0800, h+u, vid=10)


def ipv6() -> bytes:
    u = udp(b"SAD-IPv6", A6, B6, 6)
    h = struct.pack("!IHBB16s16s", 6 << 28, len(u), 17, 64, A6, B6)
    return eth(M1, M2, 0x86DD, h+u)


def muestra() -> bytes:
    # PCAP clásico little-endian, microsegundos, versión 2.4, snaplen, LINKTYPE_ETHERNET=1.
    datos = bytearray(struct.pack("<IHHIIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1))
    for i, frame in enumerate((arp(1), arp(2), ipv4(), ipv6())):
        datos.extend(struct.pack("<IIII", 1767225600 + i, 0, len(frame), len(frame)))
        datos.extend(frame)
    return bytes(datos)


if __name__ == "__main__":
    d = Path(__file__).resolve().parents[1] / "resultados"
    d.mkdir(exist_ok=True)
    if d.is_symlink() or not d.is_dir():
        raise ValueError("se exige carpeta de resultados propia")
    ruta = d / "muestra-red.pcap"
    # No sobrescribe archivos existentes. Genera solo el nombre constante.
    with ruta.open("xb") as f:
        f.write(muestra())
    print("PCAP sintético:", ruta.name, len(muestra()), "bytes")
