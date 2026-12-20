"""Grupos multiplicativos pequeños: unidades, orden, generadores y subgrupos."""
from math import gcd

def mod(m):
    if type(m) is not int or not 2<=m<=251:raise ValueError("módulo pequeño")

def unidades(m):
    mod(m)
    return tuple(a for a in range(1,m) if gcd(a,m)==1)

def orbita(a,m):
    mod(m)
    if type(a) is not int or not 1<=a<m or gcd(a,m)!=1:
        raise ValueError("no es unidad")
    valores=[];x=1
    for _ in range(m):
        valores.append(x);x=x*a%m
        if x==1:return tuple(valores)
    raise AssertionError("grupo inválido")

def orden(a,m):
    return len(orbita(a,m))

def generadores(m):
    u=unidades(m)
    return tuple(a for a in u if orden(a,m)==len(u))

if __name__=="__main__":
    for m in (8,15,17):
        print(m,"unidades",unidades(m),"generadores",generadores(m))
    print("órbita 4 mod 17",orbita(4,17))
