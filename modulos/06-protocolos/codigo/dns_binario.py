"""Serialización y lectura de una respuesta DNS sintética; sin sockets ni resolución real."""
import struct
import ipaddress

MAX = 4096


def nombre_wire(nombre):
    if not isinstance(nombre,str) or len(nombre)>253:
        raise ValueError("nombre inválido")
    etiquetas=(nombre[:-1] if nombre.endswith(".") else nombre).split(".")
    if not etiquetas or any(not s or len(s)>63 for s in etiquetas):
        raise ValueError("etiqueta inválida")
    try: partes=[s.encode("ascii") for s in etiquetas]
    except UnicodeEncodeError as e: raise ValueError("usar ASCII en laboratorio") from e
    if any(any(c not in b"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-" for c in s) for s in partes):
        raise ValueError("subconjunto LDH")
    b=b"".join(bytes([len(s)])+s for s in partes)+b"\x00"
    if len(b)>255: raise ValueError("nombre demasiado largo")
    return b


def nombre_desde(datos, inicio):
    """Expansión acotada de punteros hacia posiciones anteriores."""
    pos=inicio; fin=None; etiquetas=[]; vistos=set(); largo=1
    if not 0<=inicio<len(datos): raise ValueError("offset")
    for _ in range(128):
        if pos>=len(datos) or pos in vistos: raise ValueError("nombre truncado/cíclico")
        vistos.add(pos)
        n=datos[pos]
        if n==0:
            return ".".join(etiquetas)+".", fin if fin is not None else pos+1
        if n&0xC0==0xC0:
            if pos+1>=len(datos): raise ValueError("puntero truncado")
            objetivo=((n&0x3F)<<8)|datos[pos+1]
            if objetivo>=pos: raise ValueError("puntero fuera del subconjunto")
            if fin is None: fin=pos+2
            pos=objetivo; continue
        if n>63 or pos+1+n>len(datos): raise ValueError("etiqueta inválida")
        v=datos[pos+1:pos+1+n]
        if any(c not in b"abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-" for c in v):
            raise ValueError("etiqueta fuera del subconjunto")
        largo+=1+n
        if largo>255: raise ValueError("nombre expandido demasiado largo")
        etiquetas.append(v.decode("ascii")); pos+=1+n
    raise ValueError("demasiadas etiquetas")


def muestra():
    pregunta=nombre_wire("portal.sad.example")+struct.pack("!HH",1,1)
    respuesta=bytes.fromhex("c00c")+struct.pack("!HHIH",1,1,300,4)+ipaddress.IPv4Address("192.0.2.10").packed
    return struct.pack("!6H",0x1234,0x8180,1,1,0,0)+pregunta+respuesta


def leer(datos):
    if type(datos) is not bytes or not 12<=len(datos)<=MAX: raise ValueError("tamaño DNS")
    ident,flags,qd,an,ns,ar=struct.unpack_from("!6H",datos)
    if (qd,ns,ar)!=(1,0,0) or not 0<=an<=8 or flags & 0x7800:
        raise ValueError("fuera del subconjunto")
    nombre,pos=nombre_desde(datos,12)
    if pos+4>len(datos): raise ValueError("pregunta truncada")
    qt,qc=struct.unpack_from("!HH",datos,pos); pos+=4
    rr=[]
    for _ in range(an):
        owner,pos=nombre_desde(datos,pos)
        if pos+10>len(datos): raise ValueError("RR truncado")
        tipo,clase,ttl,n=struct.unpack_from("!HHIH",datos,pos); pos+=10
        if pos+n>len(datos): raise ValueError("RDATA truncado")
        valor=datos[pos:pos+n]; pos+=n
        if clase!=1 or (tipo,n) not in ((1,4),(28,16)): raise ValueError("RR no soportado")
        rr.append({"nombre":owner,"tipo":tipo,"ttl":ttl,"valor":str(ipaddress.ip_address(valor))})
    if pos!=len(datos): raise ValueError("bytes sobrantes")
    return {"id":ident,"qr":bool(flags&0x8000),"tc":bool(flags&0x200),
            "rd":bool(flags&0x100),"ra":bool(flags&0x80),"rcode":flags&15,
            "pregunta":nombre,"qtype":qt,"qclass":qc,"respuestas":rr}


if __name__=="__main__":
    print(muestra().hex(" ")); print(leer(muestra()))
