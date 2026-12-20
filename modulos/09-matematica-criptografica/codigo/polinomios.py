"""Anillo de juguete Z_17[X]/(X^4+1) y modelo de ecuación lineal ruidosa.
NO es ML-KEM, ni cifrado, ni seguridad postcuántica."""
Q=17;N=4

def validar(a):
    if type(a) not in (tuple,list) or len(a)!=N or any(type(x) is not int or abs(x)>10**6 for x in a):
        raise ValueError("4 coeficientes enteros pequeños")
    return tuple(x%Q for x in a)

def suma(a,b):
    a=validar(a);b=validar(b)
    return tuple((x+y)%Q for x,y in zip(a,b))

def mul(a,b):
    a=validar(a);b=validar(b);r=[0]*N
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            k=i+j
            if k>=N:r[k-N]-=x*y
            else:r[k]+=x*y
    return tuple(x%Q for x in r)

def ruido_demo():
    # Parámetros fijos, ruido simbólico conocido, no recuperación de secretos.
    a=(1,2,3,4);s=(2,0,1,0);e=(1,0,-1,0)
    limpio=mul(a,s)
    observado=suma(limpio,e)
    return limpio,observado,tuple((b-c)%Q for b,c in zip(observado,limpio))

if __name__=="__main__":
    print("X^4",mul((0,0,0,1),(0,1,0,0)))
    print("producto",mul((1,2,0,0),(3,1,0,0)))
    print("ecuación ruidosa",ruido_demo())
