"""Euclides, inversos, exponenciación y CRT en enteros didácticos."""
from math import gcd

def validar(a,m):
    if type(a) is not int or type(m) is not int or not 2<=m<=10**12 or abs(a)>10**18:
        raise ValueError("entrada fuera de límites didácticos")

def egcd(a,b):
    if type(a) is not int or type(b) is not int or abs(a)>10**18 or abs(b)>10**18 or (a==b==0):
        raise ValueError("enteros")
    r0,r1=abs(a),abs(b);u0,u1=1,0;v0,v1=0,1
    while r1:
        q,r=divmod(r0,r1)
        r0,r1=r1,r
        u0,u1=u1,u0-q*u1
        v0,v1=v1,v0-q*v1
    return r0,u0*(-1 if a<0 else 1),v0*(-1 if b<0 else 1)

def inverso(a,m):
    validar(a,m)
    g,u,_=egcd(a,m)
    if g!=1:
        raise ValueError("no existe inverso")
    return u%m

def potencia(a,e,m):
    validar(a,m)
    if type(e) is not int or not 0<=e<=10**12:
        raise ValueError("exponente")
    r=1;a%=m
    while e:
        if e&1:r=r*a%m
        a=a*a%m;e>>=1
    return r

def crt(a,m,b,n):
    validar(a,m);validar(b,n)
    if m*n>10**12 or gcd(m,n)!=1:
        raise ValueError("módulos coprimos, producto acotado")
    t=(b-a)*inverso(m,n)%n
    return (a+m*t)%(m*n),m*n

if __name__=="__main__":
    print("Bézout",egcd(240,46))
    print("inverso 17 mod 3120",inverso(17,3120))
    print("7^13 mod 19",potencia(7,13,19))
    print("CRT",crt(2,3,3,5))
