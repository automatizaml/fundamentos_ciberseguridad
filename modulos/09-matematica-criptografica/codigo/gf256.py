"""GF(2^8) con polinomio irreducible 0x11b (aritmética, NO implementación AES)."""
def byte(x):
    if type(x) is not int or not 0<=x<256:raise ValueError("octeto")

def suma(a,b):
    byte(a);byte(b)
    return a^b

def mul(a,b):
    byte(a);byte(b);r=0
    for _ in range(8):
        if b&1:r^=a
        a=(a<<1)^ (0x11b if a&0x80 else 0)
        b>>=1
    return r

def potencia(a,n):
    byte(a)
    if type(n) is not int or not 0<=n<=65535:raise ValueError("exponente")
    r=1
    while n:
        if n&1:r=mul(r,a)
        a=mul(a,a);n>>=1
    return r

def inverso(a):
    byte(a)
    if not a:raise ValueError("cero sin inverso")
    return potencia(a,254)

if __name__=="__main__":
    print("57 XOR 83 =",hex(suma(0x57,0x83)))
    print("57 por 83 =",hex(mul(0x57,0x83)))
    print("inverso 53 =",hex(inverso(0x53)))
