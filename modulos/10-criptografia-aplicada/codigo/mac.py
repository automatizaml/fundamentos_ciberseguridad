"""Demostraciones HMAC en memoria: codificación inequívoca y rechazo de replay."""
import hmac,hashlib,secrets
from dataclasses import dataclass

def formula(k,m):
    # Ilustración del RFC 2104 con datos públicos exclusivamente.
    if len(k)>64:k=hashlib.sha256(k).digest()
    k=k.ljust(64,b'\0')
    return hashlib.sha256(bytes(x^0x5c for x in k)+
        hashlib.sha256(bytes(x^0x36 for x in k)+m).digest()).digest()

def frame(*fields):
    result=b''
    for f in fields:
        if type(f) is not bytes or len(f)>4096:raise ValueError("campo binario acotado")
        result+=len(f).to_bytes(4,'big')+f
    return result

@dataclass(frozen=True)
class Event:
    tenant: bytes
    ident: bytes
    timestamp: int
    payload: bytes

def message(e):
    if type(e.timestamp) is not int or not 0<=e.timestamp<2**64:raise ValueError("timestamp")
    return frame(b'curso10-evento-v1',e.tenant,e.ident,e.timestamp.to_bytes(8,'big'),e.payload)

def tag(key,e):
    return hmac.digest(key,message(e),'sha256')

class Receiver:
    """Solo modelo secuencial, sin persistencia ni reloj real. No servidor."""
    def __init__(self,key,tenant):
        self.key,self.tenant=key,tenant
        self.seen=set()
    def accept(self,event,mac,now):
        if (event.tenant!=self.tenant or type(mac) is not bytes or len(mac)!=32
            or type(now) is not int or abs(now-event.timestamp)>60):
            return False
        if not hmac.compare_digest(tag(self.key,event),mac): return False
        if event.ident in self.seen or len(self.seen)>=128:return False
        self.seen.add(event.ident)
        return True

if __name__=='__main__':
    key=secrets.token_bytes(32)
    e=Event(b'A',b'test1',1000,b'evento sintetico')
    t=tag(key,e);r=Receiver(key,b'A')
    print('formula coincide:',formula(b'publica',b'mensaje')==hmac.digest(b'publica',b'mensaje','sha256'))
    print('valido/repetido:',r.accept(e,t,1000),r.accept(e,t,1000))
