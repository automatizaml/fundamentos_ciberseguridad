"""Modelo aritmético offline: TCP secuencia/ACK; no genera tráfico."""
import struct

MOD = 1 << 32
FLAGS = {0x80:"CWR", 0x40:"ECE", 0x20:"URG", 0x10:"ACK",
         0x08:"PSH", 0x04:"RST", 0x02:"SYN", 0x01:"FIN"}


def siguiente(seq: int, datos: int, syn=False, fin=False) -> int:
    if type(seq) is not int or not 0 <= seq < MOD:
        raise ValueError("secuencia de 32 bits")
    if type(datos) is not int or not 0 <= datos <= 65535:
        raise ValueError("tamaño fuera del modelo")
    if type(syn) is not bool or type(fin) is not bool:
        raise ValueError("banderas booleanas")
    return (seq + datos + syn + fin) % MOD


def cabecera(segmento: bytes) -> dict:
    """Subconjunto de TCP: cabecera base, opciones opacas, sin validar checksum IP."""
    if len(segmento) < 20 or len(segmento) > 65535:
        raise ValueError("longitud TCP inválida")
    src, dst, seq, ack, offset, flags, win, suma, urg = struct.unpack_from("!HHIIBBHHH", segmento)
    largo = (offset >> 4)*4
    if largo < 20 or largo > min(60, len(segmento)):
        raise ValueError("data offset inválido")
    return {"origen":src, "destino":dst, "seq":seq, "ack":ack,
            "cabecera":largo, "flags":[f for b,f in FLAGS.items() if flags & b],
            "ventana_campo":win, "checksum_campo":suma, "urgente":urg,
            "opciones":segmento[20:largo].hex(), "datos":len(segmento)-largo}


def ejemplo() -> list[dict]:
    # Secuencias inventadas, no son tráfico real. A y B tienen espacio independiente.
    pasos = [
        ("A→B",1000,0,0,True,False,"SYN"),
        ("B→A",5000,1001,0,True,False,"SYN ACK"),
        ("A→B",1001,5001,0,False,False,"ACK"),
        ("A→B",1001,5001,120,False,False,"ACK datos"),
        ("B→A",5001,1121,0,False,False,"ACK"),
        ("A→B",1121,5001,0,False,True,"FIN ACK"),
        ("B→A",5001,1122,0,False,False,"ACK"),
        ("B→A",5001,1122,0,False,True,"FIN ACK"),
        ("A→B",1122,5002,0,False,False,"ACK"),
    ]
    return [{"sentido":d,"seq":s,"ack":a,"bytes":n,"flags":f,
             "seq_siguiente":siguiente(s,n,syn,fin)} for d,s,a,n,syn,fin,f in pasos]


if __name__ == "__main__":
    for r in ejemplo():
        print(r)
    # Cabecera TCP artificial, checksum nulo como campo sin validar.
    print(cabecera(struct.pack("!HHIIBBHHH",49152,8080,1001,5001,0x50,0x18,4096,0,0)+b"hola"))
