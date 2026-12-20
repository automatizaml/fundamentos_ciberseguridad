"""ICMPv4/v6 artificial: cabecera, checksum, echo y campos de error. Nunca transmite."""
import struct
import ipaddress as ip


def checksum(datos):
    if len(datos)%2: datos+=b"\0"
    n=sum(struct.unpack("!%dH"%(len(datos)//2),datos))
    while n>>16: n=(n&0xffff)+(n>>16)
    return (~n)&0xffff


def pseudo6(src,dst,largo):
    return ip.IPv6Address(src).packed+ip.IPv6Address(dst).packed+struct.pack("!I3xB",largo,58)


def mensaje(tipo,codigo,resto,datos,src=None,dst=None):
    """Únicamente construir bytes sintéticos; no sockets."""
    if not 0<=tipo<=255 or not 0<=codigo<=255 or len(resto)!=4 or len(datos)>2048:
        raise ValueError("campos")
    if (src is None)!=(dst is None): raise ValueError("contexto v6 incompleto")
    m=struct.pack("!BBH",tipo,codigo,0)+resto+datos
    p=b"" if src is None else pseudo6(src,dst,len(m))
    return m[:2]+struct.pack("!H",checksum(p+m))+m[4:]


def leer(m,version=4,src=None,dst=None):
    if type(m) is not bytes or not 8<=len(m)<=2056 or version not in (4,6): raise ValueError("tamaño/versión")
    if version==6 and (src is None or dst is None): raise ValueError("IPv6 necesita pseudoheader")
    p=b"" if version==4 else pseudo6(src,dst,len(m))
    t,c,cs=struct.unpack_from("!BBH",m)
    r={"tipo":t,"codigo":c,"checksum":cs,"valido":checksum(p+m)==0,"datos":len(m)-8}
    if (version==4 and t in (0,8)) or (version==6 and t in (128,129)):
        r["id"],r["secuencia"]=struct.unpack_from("!HH",m,4)
    elif version==4 and (t,c)==(3,4): r["mtu"]=struct.unpack_from("!H",m,6)[0]
    elif version==6 and t==2: r["mtu"]=struct.unpack_from("!I",m,4)[0]
    return r


if __name__=="__main__":
    q=mensaje(8,0,struct.pack("!HH",7,1),b"SAD-DEMO")
    print(q.hex(" "),leer(q))
    src,dst="2001:db8:7::1","2001:db8:7::2"
    q6=mensaje(128,0,struct.pack("!HH",7,1),b"SAD-DEMO",src,dst)
    print(q6.hex(" "),leer(q6,6,src,dst))
