"""Parser defensivo de una cabecera de longitud ficticia: sin IO ni datos externos."""
MAX=32

def longitud_valida(total, inicio, n, maximo=MAX):
    if any(type(x) is not int for x in (total,inicio,n,maximo)):
        raise TypeError("enteros")
    # Resta después de comprobar el desplazamiento; portable a enteros acotados.
    return 0<=inicio<=total and 0<=n<=maximo and n<=total-inicio

def decodificar(mensaje):
    if type(mensaje) is not bytes or len(mensaje)<2: raise ValueError("cabecera")
    n=int.from_bytes(mensaje[:2],"big")
    if not longitud_valida(len(mensaje),2,n) or n!=len(mensaje)-2:
        raise ValueError("longitud")
    return mensaje[2:]

def demo():
    return {"valido":decodificar(b"\x00\x03ABC")==b"ABC",
            "incompleto":longitud_valida(4,2,3),
            "fuera":longitud_valida(4,5,0)}
if __name__=="__main__": print(demo())
