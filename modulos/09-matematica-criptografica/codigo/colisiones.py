"""Probabilidad exacta del cumpleaños en espacio uniforme pequeño.
Aproximación estable para universos grandes, sin buscar colisiones de hashes."""
from fractions import Fraction
from math import expm1,log2

def exacta(n,k):
    if type(n) is not int or not 1<=n<=10**6 or type(k) is not int or not 0<=k<=1000:
        raise ValueError("universo o muestra")
    if k>n:return Fraction(1)
    q=Fraction(1)
    for i in range(k):q*=Fraction(n-i,n)
    return 1-q

def aproximada(bits,k):
    if type(bits) is not int or not 1<=bits<=512 or type(k) is not int or not 0<=k<=1<<256:
        raise ValueError("bits/muestra")
    if k>2**bits:return 1.0
    return -expm1(-k*(k-1)/(2*(2**bits)))

def exponente_espacio(n):
    if type(n) is not int or n<=0:raise ValueError("espacio")
    return log2(n)

if __name__=="__main__":
    print("365,23 exacta:",float(exacta(365,23)))
    print("32 bits, 10000:",aproximada(32,10000))
    print("64 bits, 1000000:",aproximada(64,1000000))
