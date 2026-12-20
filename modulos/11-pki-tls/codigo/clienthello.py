"""Inspección del primer ClientHello producido localmente en MemoryBIO; sin captura."""
import ssl
from tls_bio import endpoint,contexts
from pki import build,files

class Reader:
    def __init__(self,data):self.d=data;self.i=0
    def take(self,n):
        if n<0 or n>len(self.d)-self.i:raise ValueError('truncado')
        x=self.d[self.i:self.i+n];self.i+=n;return x
    def num(self,n):return int.from_bytes(self.take(n),'big')
    def vec(self,n):return self.take(self.num(n))
    def done(self):return self.i==len(self.d)

def pairs(data):
    if len(data)%2:raise ValueError('vector impar')
    return tuple(data[i:i+2].hex() for i in range(0,len(data),2))

def parse(record):
    if type(record) is not bytes or len(record)>65536:raise ValueError('límite')
    r=Reader(record)
    if r.num(1)!=22:raise ValueError('no handshake')
    r.take(2);body=r.vec(2)
    if not r.done():raise ValueError('solo un registro')
    q=Reader(body)
    if q.num(1)!=1:raise ValueError('no ClientHello')
    h=Reader(q.vec(3))
    if not q.done():raise ValueError('solo un mensaje')
    legacy=h.take(2).hex();h.take(32);h.vec(1)
    suites=pairs(h.vec(2));h.vec(1);ext=Reader(h.vec(2))
    if not h.done():raise ValueError('bytes sobrantes')
    out={'legacy_version':legacy,'suites':suites,'versions':(), 'sni':(), 'alpn':(), 'groups':(), 'signature_algorithms':()}
    seen=set()
    while not ext.done():
        typ=ext.num(2);val=Reader(ext.vec(2))
        if typ in seen:raise ValueError('extensión duplicada')
        seen.add(typ)
        if typ==43:out['versions']=pairs(val.vec(1))
        elif typ==10:out['groups']=pairs(val.vec(2))
        elif typ==13:out['signature_algorithms']=pairs(val.vec(2))
        elif typ==0:
            names=Reader(val.vec(2));a=[]
            while not names.done():
                if names.num(1)!=0:raise ValueError('tipo SNI')
                a.append(names.vec(2).decode('ascii'))
            out['sni']=tuple(a)
        elif typ==16:
            names=Reader(val.vec(2));a=[]
            while not names.done():a.append(names.vec(1).decode('ascii'))
            out['alpn']=tuple(a)
        else:continue
        if not val.done():raise ValueError('extensión mal formada')
    return out

def preview():
    with files(build()) as p:
        c,_=contexts(p);e=endpoint(c)
        try:e.sslobj.do_handshake()
        except ssl.SSLWantReadError:pass
        return parse(e.outgoing.read())

if __name__=='__main__':print(preview())
