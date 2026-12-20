"""Modelo de unicidad, NO asignador de nonces real. Estado de una sola ejecución."""
from math import expm1

class Counter:
    def __init__(self,epoch,limit=2**32):
        if type(epoch) is not bytes or len(epoch)!=8 or type(limit) is not int or not 1<=limit<=2**32:
            raise ValueError("prefijo y limite")
        self.epoch,self.limit,self.next=epoch,limit,0
    def issue(self):
        if self.next>=self.limit:raise OverflowError("rotar antes de continuar")
        n=self.epoch+self.next.to_bytes(4,'big')
        self.next+=1
        return n

def collision_estimate(q,bits=96):
    if type(q) is not int or not 0<=q<=10**15 or type(bits) is not int or not 1<=bits<=256:
        raise ValueError("rango")
    return -expm1(-q*(q-1)/(2*2**bits))

if __name__=='__main__':
    a=Counter(b'PUBLICO1',3)
    print('tres unicos:',len({a.issue() for _ in range(3)})==3)
    try:a.issue()
    except OverflowError:print('limite bloqueado')
    print('10^9 sorteos, aproximacion:',collision_estimate(10**9))
