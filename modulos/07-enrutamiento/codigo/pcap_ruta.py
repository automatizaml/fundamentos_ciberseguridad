"""PCAP offline con Echo request/reply y error ICMP sintéticos en mismo LAN ficticio."""
from pathlib import Path
import struct
import ipaddress as ip
from icmp_binario import checksum,mensaje

A=ip.IPv4Address("192.0.2.10").packed
R=ip.IPv4Address("192.0.2.1").packed
B=ip.IPv4Address("192.0.2.20").packed
D=ip.IPv4Address("203.0.113.20").packed
MA=bytes.fromhex("020000000010");MR=bytes.fromhex("020000000001");MB=bytes.fromhex("020000000020")


def ipv4(src,dst,cuerpo,ttl,ident,proto=1,flags=0):
    h=struct.pack("!BBHHHBBH4s4s",0x45,0,20+len(cuerpo),ident,flags,ttl,proto,0,src,dst)
    return h[:10]+struct.pack("!H",checksum(h))+h[12:]+cuerpo


def lan(srcmac,dstmac,paquete):
    return (dstmac+srcmac+b"\x08\x00"+paquete).ljust(60,b"\0")


def tramas():
    q=mensaje(8,0,struct.pack("!HH",7,1),b"SAD-DEMO")
    r=mensaje(0,0,struct.pack("!HH",7,1),b"SAD-DEMO")
    # Caso distinto: paquete a otra red TTL=1, envía a MAC del gateway; router devuelve error citado.
    q2=mensaje(8,0,struct.pack("!HH",7,2),b"SAD-DEMO")
    original=ipv4(A,D,q2,1,3)
    err=mensaje(11,0,b"\0"*4,original[:28])
    # Segundo escenario MTU: datagrama IPv4 DF, 1408 B UDP, link ficticio siguiente MTU 1400.
    u=struct.pack("!HHHH",53000,53001,1408,0)+b"X"*1400 # checksum UDP cero permitido IPv4
    grande=ipv4(A,D,u,64,5,17,0x4000)
    e2=mensaje(3,4,struct.pack("!HH",0,1400),grande[:28])
    return [lan(MA,MB,ipv4(A,B,q,64,1)),lan(MB,MA,ipv4(B,A,r,64,2)),
            lan(MA,MR,original),lan(MR,MA,ipv4(R,A,err,64,4)),
            lan(MA,MR,grande),lan(MR,MA,ipv4(R,A,e2,64,6))]


def muestra():
    out=bytearray(struct.pack("<IHHIIII",0xa1b2c3d4,2,4,0,0,65535,1))
    for i,f in enumerate(tramas()):
        out.extend(struct.pack("<IIII",1767225600,i*10000,len(f),len(f)));out.extend(f)
    return bytes(out)


if __name__=="__main__":
    p=Path(__file__).resolve().parents[1]/"resultados"
    p.mkdir(exist_ok=True)
    if p.is_symlink() or not p.is_dir(): raise ValueError("carpeta de práctica requerida")
    with (p/"rutas.pcap").open("xb") as f: f.write(muestra())
    print("rutas.pcap",len(muestra()),"bytes",len(tramas()),"registros")
