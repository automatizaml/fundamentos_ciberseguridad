"""Representación exacta de octetos y palabras. No cifra información."""
def empaquetar(n,ancho,orden="big"):
    if type(n) is not int or type(ancho) is not int or not 1<=ancho<=128 or not 0<=n<256**ancho or orden not in {"big","little"}:
        raise ValueError("entero, ancho o endian")
    return n.to_bytes(ancho,orden)

def desempaquetar(datos,orden="big"):
    if type(datos) is not bytes or not 1<=len(datos)<=128 or orden not in {"big","little"}:
        raise ValueError("octetos")
    return int.from_bytes(datos,orden)

def xor(a,b):
    if type(a) is not bytes or type(b) is not bytes or len(a)!=len(b) or not 1<=len(a)<=1024:
        raise ValueError("longitud")
    return bytes(x^y for x,y in zip(a,b))

def rotar_izq(n,k,w=8):
    if any(type(x) is not int for x in (n,k,w)) or not 1<=w<=1024 or not 0<=n<2**w or k<0:
        raise ValueError("palabra")
    k%=w
    return ((n<<k)|(n>>(w-k))) & ((1<<w)-1)

if __name__=="__main__":
    for orden in ("big","little"):
        b=empaquetar(0x1234,2,orden)
        print(orden,b.hex(),desempaquetar(b,orden))
    print("XOR",xor(bytes.fromhex("a5"),bytes.fromhex("3c")).hex())
    print("rotación",hex(rotar_izq(0x91,1)))
