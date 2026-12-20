"""Igualdades matemáticas con constantes públicas de juguete, no cifrado real.
No genera claves, no admite datos externos, no implementa protocolos."""
def rsa_identidad(m):
    # Constantes para estudiar la permutación sobre residuos; NO RSA seguro.
    if type(m) is not int or not 0<=m<55:raise ValueError("residuo 0..54")
    p,q,e,d=5,11,3,27
    n=p*q
    c=pow(m,e,n)
    return c,pow(c,d,n)

def dh_identidad():
    # Exponentes públicos en la práctica, no secretos. No autenticación/KDF.
    p,g,a,b=23,5,6,15
    x,y=pow(g,a,p),pow(g,b,p)
    return x,y,pow(y,a,p),pow(x,b,p)

if __name__=="__main__":
    print("RSA juguete, residuo 7",rsa_identidad(7))
    print("DH juguete, valores públicos y coincidencia",dh_identidad())
