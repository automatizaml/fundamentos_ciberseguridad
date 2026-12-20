"""Álgebra modular de juguete, n=4, q=17. No implementa KEM/firma ni claves."""
Q=17;N=4
def norm(a):
    if len(a)!=N or any(type(x) is not int or abs(x)>10000 for x in a):raise ValueError('polinomio')
    return tuple(x%Q for x in a)
def mul(a,b):
    a,b=norm(a),norm(b);out=[0]*N
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            k=i+j;out[k%N]+=x*y*(1 if k<N else -1)
    return tuple(x%Q for x in out)
def add(a,b):return tuple((x+y)%Q for x,y in zip(norm(a),norm(b)))
def compress(x,d,q=3329):
    if type(x) is not int or type(d) is not int or not 1<=d<=12 or q not in (17,3329) or not 0<=x<q:raise ValueError('rango')
    return ((x*(1<<d)+q//2)//q)%(1<<d)
def decompress(y,d,q=3329):
    if type(y) is not int or type(d) is not int or not 1<=d<=12 or q not in (17,3329) or not 0<=y<1<<d:raise ValueError('rango')
    return (y*q+(1<<(d-1)))//(1<<d)
def distance(a,b,q):return min((a-b)%q,(b-a)%q)
def error(d,q=3329):
    return max(distance(x,decompress(compress(x,d,q),d,q),q) for x in range(q))
if __name__=='__main__':
    print('x^3*x:',mul((0,0,0,1),(0,1,0,0)))
    print('error circular d=4,10,11:',[error(d) for d in (4,10,11)])
