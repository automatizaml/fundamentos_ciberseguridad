"""Grupo didáctico y^2=x^3+2x+2 en F_17. No ECC productiva, ni claves reales.
Punto infinito: None. Fórmulas afines, sin tiempo constante."""
P=17;A=2;B=2;G=(5,1)

def valido(q):
    if q is None:return True
    return (type(q) is tuple and len(q)==2 and all(type(x) is int and 0<=x<P for x in q)
            and (q[1]**2-q[0]**3-A*q[0]-B)%P==0)

def opuesto(q):
    if not valido(q):raise ValueError("punto inválido")
    return None if q is None else (q[0],(-q[1])%P)

def suma(q,r):
    if not valido(q) or not valido(r):raise ValueError("punto inválido")
    if q is None:return r
    if r is None:return q
    x,y=q;u,v=r
    if x==u and (y+v)%P==0:return None
    if q==r:m=(3*x*x+A)*pow(2*y,-1,P)%P
    else:m=(v-y)*pow(u-x,-1,P)%P
    z=(m*m-x-u)%P
    return z,(m*(x-z)-y)%P

def escalar(k,q):
    if type(k) is not int or not 0<=k<=10000 or not valido(q):
        raise ValueError("escalar/punto")
    r=None
    while k:
        if k&1:r=suma(r,q)
        q=suma(q,q);k>>=1
    return r

if __name__=="__main__":
    print("G",G,"2G",escalar(2,G),"3G",escalar(3,G),"19G",escalar(19,G))
