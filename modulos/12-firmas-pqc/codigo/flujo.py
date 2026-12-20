"""Máquina de estado local, lock único, idempotencia por identidad y versión, no API ni base real."""
from dataclasses import dataclass
from threading import Lock
from evidencia import manifest,hashhex,binding
from canon import canonical
from firmas import key,sign
@dataclass(frozen=True)
class Receipt:
    event:str
    signature:bytes
    manifest:bytes
class Workflow:
    def __init__(self,tenant,doc,content,actors):
        self.tenant=tenant;self.doc=doc;self.content=content
        self.revision=1;self.actors=frozenset(actors);self.done={};self.cache={};self.audit=[];self.k=key('Ed25519');self.lock=Lock()
    def status(self):return 'completo' if self.done.keys()==self.actors else 'pendiente'
    def revise(self,content):
        with self.lock:
            if self.done:raise ValueError('crear nueva versión inmutable separada')
            self.content=content;self.revision+=1;self.cache.clear()
    def accept(self,tenant,actor,revision,digest,request_id):
        with self.lock:
            if tenant!=self.tenant or actor not in self.actors or revision!=self.revision or digest!=hashhex(self.content):raise ValueError('contexto')
            if type(request_id) is not str or not 1<=len(request_id)<=64:raise ValueError('idempotencia')
            cid=(tenant,actor,revision,request_id)
            if cid in self.cache:return self.cache[cid]
            if actor in self.done:raise ValueError('ya aceptado')
            event=f'E-{len(self.audit)+1:03}'
            m=manifest(tenant,self.doc,revision,actor,self.content,event=event)
            receipt=Receipt(event,sign(self.k,'Ed25519',binding(m)),canonical(m))
            self.done[actor]=event;self.cache[cid]=receipt;self.audit.append(event)
            return receipt
def demo():
    from aula import MENSAJE
    w=Workflow('A','D-001',MENSAJE,['usuario-A','usuario-B']);d=hashhex(MENSAJE)
    r=w.accept('A','usuario-A',1,d,'I-001')
    same=w.accept('A','usuario-A',1,d,'I-001')==r
    p=w.status();w.accept('A','usuario-B',1,d,'I-001')
    return same,p,w.status(),len(w.audit)
if __name__=='__main__':print('reintento, parcial, final, eventos:',demo())
