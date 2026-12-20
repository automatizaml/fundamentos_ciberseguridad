"""Lectura acotada de cabeceras de registros TLS de MemoryBIO propio."""
from dataclasses import dataclass
from pki import build,files
from tls_bio import contexts,connect,exchange

@dataclass(frozen=True)
class Record:
    content_type:int
    legacy_version:str
    length:int

def records(data):
    if type(data) is not bytes or len(data)>262144:raise ValueError('bytes acotados')
    out=[];i=0
    while i<len(data):
        if len(data)-i<5:raise ValueError('cabecera truncada')
        kind=data[i];length=int.from_bytes(data[i+3:i+5],'big')
        if kind not in (20,21,22,23) or length>18432 or i+5+length>len(data):
            raise ValueError('tipo/longitud fuera del modelo')
        out.append(Record(kind,data[i+1:i+3].hex(),length));i+=5+length
    return out

def demo():
    with files(build()) as path:
        c,s,cw,sw=connect(*contexts(path))
        ok,aw=exchange(c,s)
        return records(cw),records(sw),records(aw),ok

if __name__=='__main__':
    c,s,a,ok=demo()
    print('cliente tipos:',[r.content_type for r in c])
    print('servidor tipos:',[r.content_type for r in s])
    print('datos tipo:',[r.content_type for r in a],'verificados:',ok)
