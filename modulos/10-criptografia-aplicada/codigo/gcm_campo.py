"""GHASH matemático sobre entradas públicas fijas. No implementa AEAD."""
R=0xe1000000000000000000000000000000

def mul(x,y):
    if any(type(v) is not int or not 0<=v<2**128 for v in (x,y)):
        raise ValueError("128 bits")
    z=0;v=y
    for i in range(128):
        if (x>>(127-i))&1:z^=v
        v=(v>>1)^(R if v&1 else 0)
    return z

def ghash(h,a,c):
    if any(type(v) is not bytes or len(v)>1024 for v in (a,c)):
        raise ValueError("datos publicos 0..1024")
    y=0
    def pad(s):return s+bytes((-len(s))%16)
    s=pad(a)+pad(c)+(len(a)*8).to_bytes(8,'big')+(len(c)*8).to_bytes(8,'big')
    for i in range(0,len(s),16):
        y=mul(y^int.from_bytes(s[i:i+16],'big'),h)
    return y

def vector():
    h=int('66e94bd4ef8a2c3b884cfa59ca342b2e',16)
    c=bytes.fromhex('0388dace60b6a392f328c2b971b2fe78')
    e=int('58e2fccefa7e3061367f1d57a4e7455a',16)
    y=ghash(h,b'',c)
    return f'{y:032x}',f'{e^y:032x}'

if __name__=='__main__':print('GHASH y etiqueta del vector público:',vector())
