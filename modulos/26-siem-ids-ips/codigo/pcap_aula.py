"""Generación offline de PCAP Ethernet/IPv4/UDP, sin socket ni captura."""
import struct, ipaddress
from pathlib import Path
MARKER=b"LAB26-CANARY"
def checksum(data):
    if len(data)%2: data+=b"\0"
    n=sum(struct.unpack("!%dH"%(len(data)//2),data))
    while n>>16: n=(n&65535)+(n>>16)
    return (~n)&65535
def frame(payload):
    src=ipaddress.IPv4Address("192.0.2.10").packed
    dst=ipaddress.IPv4Address("192.0.2.20").packed
    udp=struct.pack("!HHHH",41000,42626,8+len(payload),0)+payload
    ip=struct.pack("!BBHHHBBH4s4s",0x45,0,20+len(udp),1,0,64,17,0,src,dst)
    ip=ip[:10]+struct.pack("!H",checksum(ip))+ip[12:]
    return bytes.fromhex("0200000000020200000000010800")+ip+udp
def pcap(payloads=(MARKER,b"LAB26-CONTROL")):
    header=struct.pack("<IHHIIII",0xa1b2c3d4,2,4,0,0,65535,1)
    return header+b"".join(struct.pack("<IIII",1760000000+i,0,len(f),len(f))+f for i,p in enumerate(payloads) for f in [frame(p)])
def read(blob):
    if len(blob)<24 or blob[:4]!=bytes.fromhex("d4c3b2a1") or struct.unpack_from("<I",blob,20)[0]!=1: raise ValueError("pcap profile")
    pos=24; result=[]
    while pos<len(blob):
        if len(blob)-pos<16: raise ValueError("truncated record")
        _,us,n,orig=struct.unpack_from("<IIII",blob,pos); pos+=16
        if us>=1000000 or n!=orig or n>65535 or pos+n>len(blob) or n<42: raise ValueError("record")
        f=blob[pos:pos+n]; pos+=n
        if f[12:14]!=b"\x08\x00" or f[14]!=0x45 or f[23]!=17 or checksum(f[14:34])!=0: raise ValueError("ip")
        total=struct.unpack_from("!H",f,16)[0]; length=struct.unpack_from("!H",f,38)[0]
        if struct.unpack_from("!H",f,20)[0]&0x3fff or total!=n-14 or length!=total-20 or length<8: raise ValueError("length")
        result.append(f[42:])
    return result
def write(path):
    # Llamar sólo con destino nuevo generado por el estudiante.
    with Path(path).open("xb") as f: f.write(pcap())
