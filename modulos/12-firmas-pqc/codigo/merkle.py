"""Árbol Merkle de aula (duplicación última hoja; tamaño vinculado a checkpoint externo)."""
from hashlib import sha256
from canon import frame
def h(b):return sha256(b).digest()
def leaf(b):return h(frame(b'hoja/v1',b))
def node(a,b):return h(frame(b'nodo/v1',a,b))
def levels(items):
    if not 1<=len(items)<=64:raise ValueError('tamaño')
    level=[leaf(i) for i in items];out=[level]
    while len(level)>1:
        level=[node(level[i],level[min(i+1,len(level)-1)]) for i in range(0,len(level),2)];out.append(level)
    return out
def root(items):return levels(items)[-1][0]
def proof(items,i):
    l=levels(items)
    if type(i) is not int or not 0<=i<len(items):raise ValueError('índice')
    p=[]
    for layer in l[:-1]:
        j=i^1;p.append(layer[min(j,len(layer)-1)]);i//=2
    return tuple(p)
def verify(b,i,size,p,r):
    if type(i) is not int or type(size) is not int or not 1<=size<=64 or not 0<=i<size:return False
    value=leaf(b);n=size;used=0
    for sib in p:
        if n<=1 or type(sib) is not bytes or len(sib)!=32:return False
        if i%2:value=node(sib,value)
        else:
            if i+1==n and sib!=value:return False
            value=node(value,sib)
        i//=2;n=(n+1)//2;used+=1
    return n==1 and value==r
def checkpoint(items):return frame(b'checkpoint/v1',len(items).to_bytes(4,'big'),root(items))
def demo():
    items=[b'alta',b'aceptacion',b'cierre'];p=proof(items,1);r=root(items)
    return len(p),verify(items[1],1,len(items),p,r),verify(b'otro',1,len(items),p,r),checkpoint(items)!=checkpoint(items+[items[-1]])
if __name__=='__main__':print('prueba, válida, alterada, tamaño vinculado:',demo())
