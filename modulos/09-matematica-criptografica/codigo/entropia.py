"""Entropía de distribuciones finitas declaradas y estimación empírica simple."""
from math import log2
from fractions import Fraction
from collections import Counter

def validar(pesos):
    if not isinstance(pesos,(tuple,list)) or not 1<=len(pesos)<=1024 or any(type(p) is not int or not 0<=p<=10**9 for p in pesos) or not sum(pesos):
        raise ValueError("pesos enteros no negativos")
    t=sum(pesos)
    return tuple(Fraction(p,t) for p in pesos)

def medidas(pesos):
    p=validar(pesos)
    return {"shannon":sum(-float(q)*log2(float(q)) for q in p if q),
            "min":-log2(float(max(p))),
            "pmax":max(p)}

def empirica(datos):
    if type(datos) is not bytes or not 1<=len(datos)<=100000:raise ValueError("muestra")
    return medidas(list(Counter(datos).values()))

if __name__=="__main__":
    for p in ([1,1,1,1],[7,1,1,1],[1,0,0,0]):
        print(p,medidas(p))
    print("empírica",empirica(b"ABABABAB"))
