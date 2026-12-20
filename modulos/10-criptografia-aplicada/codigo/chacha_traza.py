"""Quarter-round y Poly1305 con vectores públicos. No stream ni AEAD propio."""
MASK=2**32-1

def rot(x,n):return ((x<<n)|(x>>(32-n)))&MASK

def quarter(a,b,c,d):
    a=(a+b)&MASK;d=rot(d^a,16)
    c=(c+d)&MASK;b=rot(b^c,12)
    a=(a+b)&MASK;d=rot(d^a,8)
    c=(c+d)&MASK;b=rot(b^c,7)
    return a,b,c,d

def poly_demo():
    # Vector público, RFC 8439 §2.5.2; no API para autenticar datos reales.
    k=bytes.fromhex('85d6be7857556d337f4452fe42d506a80103808afb0db2fd4abff6af4149f51b')
    r=int.from_bytes(k[:16],'little') & 0x0ffffffc0ffffffc0ffffffc0fffffff
    s=int.from_bytes(k[16:],'little');p=2**130-5
    m=b'Cryptographic Forum Research Group'
    acc=0
    for i in range(0,len(m),16):
        acc=((acc+int.from_bytes(m[i:i+16]+b'\x01','little'))*r)%p
    return ((acc+s)%2**128).to_bytes(16,'little').hex()

if __name__=='__main__':
    print('quarter:',*[f'{x:08x}' for x in quarter(0x11111111,0x01020304,0x9b8d6f43,0x01234567)])
    print('Poly1305:',poly_demo())
