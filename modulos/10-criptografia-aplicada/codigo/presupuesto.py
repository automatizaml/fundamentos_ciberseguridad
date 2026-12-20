"""Cálculos de capacidad y coste; no benchmark ni recomendación universal."""
from fractions import Fraction

def bound(n,lo=0,hi=10**12):
    if type(n) is not int or not lo<=n<=hi:raise ValueError("entero acotado")
    return n

def envelope_size(n,wrap=True,base64=False):
    bound(n)
    if type(wrap) is not bool or type(base64) is not bool:raise ValueError("perfil")
    b=n+12+16+(40 if wrap else 0)
    return 4*((b+2)//3) if base64 else b

def memory_slots(memory_mib,reserved_mib,kdf_kib):
    bound(memory_mib,1);bound(reserved_mib,0,memory_mib);bound(kdf_kib,1)
    return (memory_mib-reserved_mib)*1024//kdf_kib

def seconds_to_budget(rate,operations):
    bound(rate,1);bound(operations)
    return Fraction(operations,rate)

def kms_calls(writes,reads,rewrap=0):
    # Hipótesis: un wrap/unwrap por operación y dos para rewrap.
    return bound(writes)+bound(reads)+2*bound(rewrap)

if __name__=='__main__':
    print('sobre 100 bytes sin wrap, binario/base64',envelope_size(100,False),envelope_size(100,False,True))
    print('ranuras teoricas de KDF',memory_slots(1024,512,65536))
    print('segundos a presupuesto',seconds_to_budget(1000,10**8))
    print('llamadas KMS',kms_calls(1000,3000,100))
