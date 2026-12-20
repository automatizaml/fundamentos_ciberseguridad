"""Operaciones y primera ronda AES-128; vector público fijo. No cifra datos."""
def gf_mul(a,b):
    r=0
    for _ in range(8):
        if b&1:r^=a
        a=((a<<1)^ (0x11b if a&0x80 else 0))&255
        b>>=1
    return r

def sbox(x):
    if not 0<=x<256:raise ValueError("byte")
    y=1
    if x==0:y=0
    else:
        for _ in range(254):y=gf_mul(y,x)
    def rot(z,n):return ((z<<n)|(z>>(8-n)))&255
    return y^rot(y,1)^rot(y,2)^rot(y,3)^rot(y,4)^0x63

def xor(a,b):
    if len(a)!=len(b):raise ValueError("longitud")
    return bytes(x^y for x,y in zip(a,b))

def shift(s):
    if len(s)!=16:raise ValueError("estado")
    return bytes(s[r+4*((c+r)%4)] for c in range(4) for r in range(4))

def mix(s):
    if len(s)!=16:raise ValueError("estado")
    out=[]
    for c in range(0,16,4):
        a=list(s[c:c+4])
        for i in range(4):
            out.append(gf_mul(a[i],2)^gf_mul(a[(i+1)%4],3)^a[(i+2)%4]^a[(i+3)%4])
    return bytes(out)

def first_key(k):
    if len(k)!=16:raise ValueError("AES-128")
    w=[k[i:i+4] for i in range(0,16,4)]
    t=bytes(sbox(x) for x in w[-1][1:]+w[-1][:1])
    t=xor(t,b'\x01\x00\x00\x00')
    for j in range(4):
        w.append(xor(w[j],t));t=w[-1]
    return b''.join(w[4:])

def trace():
    k=bytes(range(16));p=bytes.fromhex('00112233445566778899aabbccddeeff')
    start=xor(p,k);sub=bytes(sbox(x) for x in start)
    sh=shift(sub);mi=mix(sh);rk=first_key(k)
    return start,sub,sh,mi,rk,xor(mi,rk)

if __name__=='__main__':
    for name,x in zip(('AddRoundKey 0','SubBytes','ShiftRows','MixColumns','RoundKey 1','AddRoundKey 1'),trace()):
        print(name,x.hex())
