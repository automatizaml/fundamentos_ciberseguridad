"""Estados ACME simplificados, sin HTTP, DNS, CA pública ni certificados emitidos."""
from enum import Enum
from hashlib import sha256
import base64
class Status(Enum):
    PENDING='pending';READY='ready';PROCESSING='processing';VALID='valid';INVALID='invalid'

def dns_value(key_authorization):
    if type(key_authorization) is not bytes or not 1<=len(key_authorization)<=1024:raise ValueError('vector local')
    return base64.urlsafe_b64encode(sha256(key_authorization).digest()).rstrip(b'=').decode('ascii')

class Order:
    def __init__(self,names):
        if not names or len(names)>8 or set(names)-{'portal.test','api.test'}:raise ValueError('solo nombres de aula')
        self.names=frozenset(names);self.validated=set();self.status=Status.PENDING
    def authorization(self,name,valid):
        if self.status!=Status.PENDING or name not in self.names:raise ValueError('transición')
        if not valid:self.status=Status.INVALID;return
        self.validated.add(name)
        if self.validated==self.names:self.status=Status.READY
    def finalize(self,csr_names):
        if self.status!=Status.READY or frozenset(csr_names)!=self.names:raise ValueError('CSR no coincide o no listo')
        self.status=Status.PROCESSING
    def complete(self,ok):
        if self.status!=Status.PROCESSING:raise ValueError('transición')
        self.status=Status.VALID if ok else Status.INVALID

if __name__=='__main__':
    o=Order(['portal.test','api.test'])
    o.authorization('portal.test',True);print(o.status.value)
    o.authorization('api.test',True);print(o.status.value)
    o.finalize(['api.test','portal.test']);print(o.status.value)
    o.complete(True);print(o.status.value)
