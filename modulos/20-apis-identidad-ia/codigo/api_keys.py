"""Credenciales de servicio aleatorias y hash al reposo, política por cliente."""
import hashlib,secrets
from dataclasses import dataclass
@dataclass(frozen=True)
class Llave:
    tenant:str
    permisos:frozenset
    exp:int
class Registro:
    def __init__(self):self.datos={}
    def emitir(self,tenant,permisos,exp):
        raw=secrets.token_urlsafe(32);self.datos[hashlib.sha256(raw.encode()).digest()]=Llave(tenant,frozenset(permisos),exp);return raw
    def buscar(self,raw,tenant,permiso,ahora):
        if not isinstance(raw,str) or len(raw)>128:return False
        d=hashlib.sha256(raw.encode()).digest();k=self.datos.get(d)
        return bool(k and k.tenant==tenant and permiso in k.permisos and ahora<k.exp)
    def revocar(self,raw):self.datos.pop(hashlib.sha256(raw.encode()).digest(),None)
def demo():
    r=Registro();k=r.emitir("A",{"doc:read"},60)
    ok=r.buscar(k,"A","doc:read",1);otro=r.buscar(k,"B","doc:read",1);edit=r.buscar(k,"A","doc:edit",1)
    r.revocar(k);return {"valido":ok,"otro_tenant":otro,"editar":edit,"revocada":r.buscar(k,"A","doc:read",2)}
if __name__=="__main__":print(demo())
