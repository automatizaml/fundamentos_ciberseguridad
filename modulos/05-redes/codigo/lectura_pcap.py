"""Lee exclusivamente el subconjunto PCAP generado por tramas_pcap.py."""
import ipaddress as ip
import json
from pathlib import Path
import struct
from ethernet import cabecera, mac_texto
from tramas_pcap import checksum

MAX_BYTES = 16384


def analizar_udp(datos, src, dst, version):
    if len(datos) < 8:
        raise ValueError("UDP incompleto")
    origen, destino, largo, suma = struct.unpack_from("!HHHH", datos)
    if largo < 8 or largo != len(datos):
        raise ValueError("longitud UDP inválida")
    pseudo = src + dst + (struct.pack("!BBH", 0, 17, largo) if version == 4
                         else struct.pack("!I3xB", largo, 17))
    if suma == 0 and version == 4:
        estado = "omitido"
    else:
        estado = "valido" if suma != 0 and checksum(pseudo + datos) == 0 else "invalido"
    return {"puerto_origen": origen, "puerto_destino": destino,
            "longitud_udp": largo, "checksum_udp": estado}


def analizar_trama(frame: bytes) -> dict:
    r = cabecera(frame)
    datos = frame[r["offset_carga"]:]
    if r["protocolo"] == "ARP":
        if len(datos) < 28:
            raise ValueError("ARP incompleto")
        ht, pt, hl, pl, op, sha, spa, tha, tpa = struct.unpack_from("!HHBBH6s4s6s4s", datos)
        if (ht, pt, hl, pl) != (1, 0x0800, 6, 4) or op not in (1, 2):
            raise ValueError("ARP fuera de subconjunto")
        r.update(operacion_arp=op, ip_origen=str(ip.IPv4Address(spa)),
                 ip_objetivo=str(ip.IPv4Address(tpa)), mac_remitente=mac_texto(sha))
    elif r["protocolo"] == "IPv4":
        if len(datos) < 20 or datos[0] != 0x45:
            raise ValueError("solo IPv4 sin opciones")
        largo = struct.unpack_from("!H", datos, 2)[0]
        flags_offset = struct.unpack_from("!H", datos, 6)[0]
        if largo < 20 or largo > len(datos) or flags_offset & 0x3fff:
            raise ValueError("longitud inválida o fragmentación fuera de modelo")
        src, dst = datos[12:16], datos[16:20]
        r.update(ip_origen=str(ip.IPv4Address(src)), ip_destino=str(ip.IPv4Address(dst)),
                 ttl=datos[8], checksum_ipv4="valido" if checksum(datos[:20])==0 else "invalido")
        if datos[9] == 17:
            r.update(analizar_udp(datos[20:largo], src, dst, 4))
    elif r["protocolo"] == "IPv6":
        if len(datos) < 40 or datos[0] >> 4 != 6:
            raise ValueError("IPv6 incompleto")
        largo = struct.unpack_from("!H", datos, 4)[0]
        if largo == 0 or 40+largo > len(datos):
            raise ValueError("IPv6 largo inválido o fuera de modelo")
        src, dst = datos[8:24], datos[24:40]
        r.update(ip_origen=str(ip.IPv6Address(src)), ip_destino=str(ip.IPv6Address(dst)), hop_limit=datos[7])
        if datos[6] == 17:
            r.update(analizar_udp(datos[40:40+largo], src, dst, 6))
        else:
            r["siguiente_cabecera"] = datos[6]
    return r


def leer(datos: bytes) -> list[dict]:
    if type(datos) is not bytes or not 24 <= len(datos) <= MAX_BYTES:
        raise ValueError("archivo fuera de límite")
    magic, major, minor, _, _, snap, link = struct.unpack_from("<IHHIIII", datos)
    if (magic, major, minor, snap, link) != (0xA1B2C3D4, 2, 4, 65535, 1):
        raise ValueError("formato PCAP no soportado")
    pos = 24
    resultado = []
    while pos < len(datos):
        if len(resultado) >= 64 or len(datos)-pos < 16:
            raise ValueError("registros demasiados o cabecera truncada")
        sec, usec, incl, orig = struct.unpack_from("<IIII", datos, pos)
        pos += 16
        if usec >= 1000000 or not 14 <= incl <= 1518 or incl != orig or pos+incl > len(datos):
            raise ValueError("registro truncado o longitud inválida")
        r = analizar_trama(datos[pos:pos+incl])
        resultado.append({"numero": len(resultado)+1, "bytes_capturados": incl, **r})
        pos += incl
    return resultado


if __name__ == "__main__":
    ruta = Path(__file__).resolve().parents[1] / "resultados" / "muestra-red.pcap"
    with ruta.open("rb") as f:
        datos = f.read(MAX_BYTES+1)
    print(json.dumps(leer(datos), indent=2, ensure_ascii=False))
