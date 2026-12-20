"""Lector TLV DER superficial de datos propios. No valida X.509 ni sustituye ASN.1."""
from pki import build,der
from dataclasses import dataclass

@dataclass(frozen=True)
class TLV:
    tag:int
    header:int
    start:int
    end:int

def read(buf,offset=0):
    if type(buf) is not bytes or len(buf)>65536 or type(offset) is not int or not 0<=offset<len(buf)-1:
        raise ValueError('entrada TLV acotada')
    tag=buf[offset];b=buf[offset+1];n=2
    if tag&31==31:raise ValueError('tag largo fuera del modelo')
    if b&128:
        k=b&127
        if k==0 or k>4 or offset+2+k>len(buf):raise ValueError('longitud DER inválida')
        raw=buf[offset+2:offset+2+k]
        if raw[0]==0:raise ValueError('longitud no mínima')
        size=int.from_bytes(raw,'big');n+=k
        if size<128:raise ValueError('longitud no mínima')
    else:size=b
    end=offset+n+size
    if end>len(buf):raise ValueError('truncado')
    return TLV(tag,n,offset+n,end)

def children(buf,parent):
    if not parent.tag&0x20:raise ValueError('no construido')
    out=[];i=parent.start
    while i<parent.end:
        if len(out)>=128:raise ValueError('límite')
        t=read(buf,i)
        if t.end>parent.end:raise ValueError('fuera del padre')
        out.append(t);i=t.end
    return out

def certificate_shape(buf):
    t=read(buf)
    if t.tag!=0x30 or t.end!=len(buf):raise ValueError('secuencia externa')
    parts=children(buf,t)
    if [p.tag for p in parts]!=[0x30,0x30,0x03]:raise ValueError('forma externa')
    return tuple((p.tag,p.end-p.start) for p in parts)

if __name__=='__main__':
    b=der(build().server.cert);print('estructura (tag, longitud variable):',certificate_shape(b))
    print('TLV INTEGER 127:',read(bytes.fromhex('02017f')))
