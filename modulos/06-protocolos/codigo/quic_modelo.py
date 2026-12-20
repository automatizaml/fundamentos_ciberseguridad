"""Codificación varint y comparación de bloqueo entre flujos: sin implementar QUIC."""
def codificar(n: int) -> bytes:
    if type(n) is not int or not 0<=n<2**62: raise ValueError("varint fuera de rango")
    for i,t in enumerate((1,2,4,8)):
        if n < 1<<(t*8-2):
            return (n | (i<<(8*t-2))).to_bytes(t,"big")
    raise ValueError("fuera de rango")


def decodificar(datos: bytes, pos=0):
    if type(datos) is not bytes or type(pos) is not int or not 0<=pos<len(datos):
        raise ValueError("posición")
    t=1<<(datos[pos]>>6)
    if pos+t>len(datos): raise ValueError("truncado")
    n=int.from_bytes(datos[pos:pos+t],"big") & ((1<<(8*t-2))-1)
    return n,pos+t


def comparar(eventos):
    """Cada evento es un identificador de pieza numerada de un flujo.
    Orden esperado fijo: A0, B0, A1, B1. No modela pérdidas reales o control de congestión.
    """
    orden=("A0","B0","A1","B1")
    visibles_tcp=[]; visibles_quic=[]; recibidos=set(); hist=[]
    for e in eventos:
        if e not in orden or e in recibidos: raise ValueError("evento fuera de modelo")
        recibidos.add(e)
        for x in orden:
            if x not in recibidos: break
            if x not in visibles_tcp: visibles_tcp.append(x)
        for f in ("A","B"):
            for x in (f+"0",f+"1"):
                if x not in recibidos: break
                if x not in visibles_quic: visibles_quic.append(x)
        hist.append({"llegada":e,"tcp":visibles_tcp.copy(),"streams":visibles_quic.copy()})
    return hist


if __name__=="__main__":
    for n in (0,63,64,16383,16384,2**30,2**62-1):
        b=codificar(n);print(n,b.hex(),decodificar(b))
    for f in comparar(["B0","B1","A1","A0"]): print(f)
