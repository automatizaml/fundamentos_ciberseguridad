"""Sesgo de reducción modular, rechazo exacto en espacio pequeño y APIs seguras.
No genera ni conserva claves o tokens de servicio. No certifica fuentes."""
from collections import Counter
import random
import secrets

def conteos(bits,n):
    if type(bits) is not int or not 1<=bits<=12 or type(n) is not int or not 1<=n<=2**bits:
        raise ValueError("universo")
    u=1<<bits;limite=u-u%n
    sesgo=Counter(x%n for x in range(u))
    rechazo=Counter(x%n for x in range(limite))
    return dict(sesgo),dict(rechazo),u-limite

def simulacion(semilla,n=8):
    if type(semilla) is not int or type(n) is not int or not 1<=n<=100:raise ValueError("simulación")
    rng=random.Random(semilla)
    return tuple(rng.randrange(6) for _ in range(n))

def api_sistema():
    # Bytes efímeros, no se revelan, persisten ni usan como credenciales.
    datos=secrets.token_bytes(16)
    entero=secrets.randbelow(6)
    return len(datos),0<=entero<6

if __name__=="__main__":
    print("8→6",conteos(3,6))
    print("reproducible",simulacion(42)==simulacion(42))
    print("API del SO: longitud y rango",api_sistema())
