"""Traza de SHA-256 para mensajes públicos de hasta 55 bytes, no biblioteca."""
import hashlib

MASK=0xffffffff
H=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=tuple(int(x,16) for x in """
428a2f98 71374491 b5c0fbcf e9b5dba5 3956c25b 59f111f1 923f82a4 ab1c5ed5
d807aa98 12835b01 243185be 550c7dc3 72be5d74 80deb1fe 9bdc06a7 c19bf174
e49b69c1 efbe4786 0fc19dc6 240ca1cc 2de92c6f 4a7484aa 5cb0a9dc 76f988da
983e5152 a831c66d b00327c8 bf597fc7 c6e00bf3 d5a79147 06ca6351 14292967
27b70a85 2e1b2138 4d2c6dfc 53380d13 650a7354 766a0abb 81c2c92e 92722c85
a2bfe8a1 a81a664b c24b8b70 c76c51a3 d192e819 d6990624 f40e3585 106aa070
19a4c116 1e376c08 2748774c 34b0bcb5 391c0cb3 4ed8aa4a 5b9cca4f 682e6ff3
748f82ee 78a5636f 84c87814 8cc70208 90befffa a4506ceb bef9a3f7 c67178f2
""".split())

def rotr(x,n):
    return ((x>>n)|(x<<(32-n)))&MASK

def padding(m):
    if type(m) is not bytes or len(m)>55:
        raise ValueError("solo un bloque de datos públicos, 0..55 bytes")
    return m+b'\x80'+bytes(55-len(m))+(8*len(m)).to_bytes(8,'big')

def schedule(m):
    b=padding(m)
    w=[int.from_bytes(b[i:i+4],'big') for i in range(0,64,4)]
    for i in range(16,64):
        x,y=w[i-15],w[i-2]
        s0=rotr(x,7)^rotr(x,18)^(x>>3)
        s1=rotr(y,17)^rotr(y,19)^(y>>10)
        w.append((w[i-16]+s0+w[i-7]+s1)&MASK)
    return w

def trace(m):
    w=schedule(m)
    a,b,c,d,e,f,g,h=H
    rounds=[]
    for i in range(64):
        s1=rotr(e,6)^rotr(e,11)^rotr(e,25)
        ch=(e&f)^((~e)&g)
        t1=(h+s1+ch+K[i]+w[i])&MASK
        s0=rotr(a,2)^rotr(a,13)^rotr(a,22)
        maj=(a&b)^(a&c)^(b&c)
        t2=(s0+maj)&MASK
        a,b,c,d,e,f,g,h=(t1+t2)&MASK,a,b,c,(d+t1)&MASK,e,f,g
        rounds.append((a,b,c,d,e,f,g,h))
    out=b''.join(((x+y)&MASK).to_bytes(4,'big') for x,y in zip(H,rounds[-1]))
    return out,rounds

if __name__=='__main__':
    d,r=trace(b'abc')
    print('W0 W15:',*[f'{schedule(b"abc")[i]:08x}' for i in (0,15)])
    print('ronda 1:',*[f'{x:08x}' for x in r[0]])
    print('digest:',d.hex(),'coincide hashlib:',d==hashlib.sha256(b'abc').digest())
