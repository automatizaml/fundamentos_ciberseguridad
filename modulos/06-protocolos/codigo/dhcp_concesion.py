"""DHCPv4: opciones sintéticas y modelo temporal de una única concesión; no usa red."""
import struct
import ipaddress

COOKIE=bytes.fromhex("63825363")


def muestra_opciones():
    # Sólo el bloque posterior al encabezado BOOTP (no paquete transmisible).
    return COOKIE + bytes([53,1,5, 1,4,255,255,255,192,
                           3,4,192,0,2,1, 6,4,192,0,2,2,
                           51,4])+struct.pack("!I",3600)+bytes([58,4])+struct.pack("!I",1800)+bytes([59,4])+struct.pack("!I",3150)+b"\xff"


def opciones(datos):
    if type(datos) is not bytes or not 5<=len(datos)<=1024 or datos[:4]!=COOKIE:
        raise ValueError("cookie/longitud")
    pos=4; out={}
    while pos<len(datos):
        cod=datos[pos]; pos+=1
        if cod==0: continue
        if cod==255:
            if any(datos[pos:]): raise ValueError("padding no nulo")
            return out
        if pos>=len(datos): raise ValueError("longitud ausente")
        n=datos[pos];pos+=1
        if pos+n>len(datos): raise ValueError("opción truncada")
        v=datos[pos:pos+n];pos+=n
        if cod in out: raise ValueError("duplicado fuera del subconjunto")
        if cod==53:
            if n!=1 or v[0] not in range(1,9): raise ValueError("tipo DHCP")
            out[cod]=v[0]
        elif cod in (51,58,59):
            if n!=4: raise ValueError("timer inválido")
            out[cod]=struct.unpack("!I",v)[0]
        elif cod==1:
            if n!=4: raise ValueError("máscara inválida")
            out[cod]=str(ipaddress.IPv4Address(v))
        elif cod in (3,6):
            if n==0 or n%4: raise ValueError("lista IP inválida")
            out[cod]=[str(ipaddress.IPv4Address(v[i:i+4])) for i in range(0,n,4)]
        else: out[cod]=v.hex()
    raise ValueError("sin END")


def estado(t, duracion, t1=None, t2=None):
    if type(t) is not int or t<0 or type(duracion) is not int or not 8<=duracion<=86400:
        raise ValueError("tiempo fuera del modelo")
    a=duracion//2 if t1 is None else t1
    b=duracion*7//8 if t2 is None else t2
    if type(a) is not int or type(b) is not int or not 0<a<b<duracion:
        raise ValueError("timers inconsistentes")
    if t>=duracion: return "EXPIRADA"
    if t>=b: return "REBINDING"
    if t>=a: return "RENEWING"
    return "BOUND"


if __name__=="__main__":
    print(opciones(muestra_opciones()))
    for t in (0,1799,1800,3149,3150,3599,3600):
        print(t,estado(t,3600))
