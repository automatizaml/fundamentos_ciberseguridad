"""Combinatoria, eventos Bernoulli, probabilidad condicional y Bayes exactos."""
from fractions import Fraction
from math import comb

def entero(n,lo,hi):
    if type(n) is not int or not lo<=n<=hi:raise ValueError("límite didáctico")

def prob(p):
    if not isinstance(p,(int,Fraction)) or type(p) is bool or not 0<=p<=1:
        raise ValueError("probabilidad racional")
    return Fraction(p)

def binomial(n,k,p):
    entero(n,0,1000);entero(k,0,n);p=prob(p)
    return comb(n,k)*p**k*(1-p)**(n-k)

def al_menos_uno(n,p):
    entero(n,0,1000);p=prob(p)
    return 1-(1-p)**n

def bayes(prior,sensibilidad,falso_positivo):
    p,s,f=map(prob,(prior,sensibilidad,falso_positivo))
    marginal=p*s+(1-p)*f
    if not marginal:raise ValueError("evento condicionante imposible")
    return p*s/marginal

def espacio(alfabeto,longitud):
    entero(alfabeto,1,1024);entero(longitud,0,256)
    return alfabeto**longitud

if __name__=="__main__":
    print("6 dígitos:",espacio(10,6))
    print("2 de 4",binomial(4,2,Fraction(1,2)))
    print(">=1 de 3",al_menos_uno(3,Fraction(1,10)))
    print("Bayes",bayes(Fraction(1,100),Fraction(99,100),Fraction(5,100)))
