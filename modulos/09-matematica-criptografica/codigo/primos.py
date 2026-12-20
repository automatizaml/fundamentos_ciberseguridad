"""División de prueba y Miller–Rabin didáctico para n < 2^32.
No genera primos ni claves criptográficas reales."""
from math import isqrt

def validar(n):
    if type(n) is not int or not 0<=n<2**32:raise ValueError("n fuera de rango")

def por_division(n):
    validar(n)
    if n<2:return False
    if n%2==0:return n==2
    return all(n%d for d in range(3,isqrt(n)+1,2))

def pasa_base(n,a):
    validar(n)
    if n<3 or n%2==0 or type(a) is not int or not 2<=a<=n-2:
        raise ValueError("n impar >=5, base válida")
    d,s=n-1,0
    while d%2==0:d//=2;s+=1
    x=pow(a,d,n)
    if x in (1,n-1):return True
    for _ in range(s-1):
        x=x*x%n
        if x==n-1:return True
        if x==1:return False
    return False

def es_primo(n):
    validar(n)
    if n<2:return False
    for p in (2,3,5,7,11,13,17):
        if n%p==0:return n==p
    # Estas bases deterministas verifican el intervalo acotado (<2^32).
    return all(pasa_base(n,a) for a in (2,3,5,7,11,13,17))

if __name__=="__main__":
    for n in (1,2,17,97,341,561,2047,65537):
        print(n,por_division(n),es_primo(n))
    print("2047 pasa base 2:",pasa_base(2047,2))
