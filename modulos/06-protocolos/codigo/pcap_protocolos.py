"""PCAP sintético: DNS y conversación TCP/HTTP. Archivo offline, jamás transmite."""
from pathlib import Path
import struct
import ipaddress
from dns_binario import muestra as dns_respuesta

C=ipaddress.IPv4Address("192.0.2.10").packed
S=ipaddress.IPv4Address("192.0.2.20").packed
MC=bytes.fromhex("020000000010")
MS=bytes.fromhex("020000000020")
REQ=b"GET /health HTTP/1.1\r\nHost: portal.sad.example\r\nConnection: close\r\n\r\n"
RESP=b"HTTP/1.1 200 OK\r\nContent-Length: 2\r\nContent-Type: text/plain\r\nConnection: close\r\n\r\nOK"


def checksum(b):
    if len(b)%2: b+=b"\x00"
    x=sum(struct.unpack(f"!{len(b)//2}H",b))
    while x>>16: x=(x&65535)+(x>>16)
    return (~x)&65535


def ip_trama(c_s, proto, cuerpo, identificador):
    src,dst=(C,S) if c_s else (S,C)
    msrc,mdst=(MC,MS) if c_s else (MS,MC)
    h=struct.pack("!BBHHHBBH4s4s",0x45,0,20+len(cuerpo),identificador,0,64,proto,0,src,dst)
    h=h[:10]+struct.pack("!H",checksum(h))+h[12:]
    return (mdst+msrc+b"\x08\x00"+h+cuerpo).ljust(60,b"\x00")


def tcp(c_s,seq,ack,flags,datos=b"",ident=0):
    src,dst=(C,S) if c_s else (S,C)
    sport,dport=(49152,80) if c_s else (80,49152)
    h=struct.pack("!HHIIBBHHH",sport,dport,seq,ack,0x50,flags,8192,0,0)
    pseudo=src+dst+struct.pack("!BBH",0,6,len(h)+len(datos))
    h=h[:16]+struct.pack("!H",checksum(pseudo+h+datos))+h[18:]
    return ip_trama(c_s,6,h+datos,ident)


def udp(c_s,datos,ident):
    src,dst=(C,S) if c_s else (S,C)
    puertos=(53000,53) if c_s else (53,53000)
    largo=8+len(datos)
    h=struct.pack("!HHHH",*puertos,largo,0)
    pseudo=src+dst+struct.pack("!BBH",0,17,largo)
    h=h[:6]+struct.pack("!H",checksum(pseudo+h+datos) or 0xffff)
    return ip_trama(c_s,17,h+datos,ident)


def tramas():
    r=dns_respuesta()
    # La respuesta DNS del otro ejercicio apunta a .10; aquí el servidor web de ejemplo es .20.
    r=r[:-4]+S
    # Pregunta original: cabecera con QR=0,RD=1 y ANCOUNT=0; RR sintético ocupa 16 bytes.
    q=struct.pack("!6H",0x1234,0x0100,1,0,0,0)+r[12:-16]
    a,b=1001+len(REQ),5001+len(RESP)
    return [
        udp(True,q,1),udp(False,r,2),
        tcp(True,1000,0,2,ident=3),tcp(False,5000,1001,0x12,ident=4),
        tcp(True,1001,5001,0x10,ident=5),
        tcp(True,1001,5001,0x18,REQ,6),
        tcp(False,5001,a,0x10,ident=7),
        tcp(False,5001,a,0x18,RESP,8),
        tcp(True,a,b,0x10,ident=9),
        tcp(False,b,a,0x11,ident=10),
        tcp(True,a,b+1,0x10,ident=11),
        tcp(True,a,b+1,0x11,ident=12),
        tcp(False,b+1,a+1,0x10,ident=13),
    ]


def muestra():
    out=bytearray(struct.pack("<IHHIIII",0xa1b2c3d4,2,4,0,0,65535,1))
    for i,frame in enumerate(tramas()):
        # Incremento sintético de 10 ms, no es medición de RTT.
        out.extend(struct.pack("<IIII",1767225600,i*10000,len(frame),len(frame)))
        out.extend(frame)
    return bytes(out)


if __name__=="__main__":
    p=Path(__file__).resolve().parents[1]/"resultados"
    p.mkdir(exist_ok=True)
    if p.is_symlink() or not p.is_dir(): raise ValueError("carpeta de práctica requerida")
    ruta=p/"protocolos.pcap"
    with ruta.open("xb") as f: f.write(muestra())
    print(ruta.name,len(muestra()),"bytes",len(tramas()),"registros")
