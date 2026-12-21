"""Aprobación humana ligada a acción/argumentos/versión, consumo local único."""
from dataclasses import dataclass
import hashlib,json
def huella(args):return hashlib.sha256(json.dumps(args,sort_keys=True,separators=(",",":")).encode()).hexdigest()
@dataclass
class Aprobacion:
    actor:str
    tenant:str
    accion:str
    args_hash:str
    version:int
    exp:int
    usado:bool=False
    def consumir(self,actor,tenant,accion,args,version,ahora,autorizado):
        if self.usado or not autorizado or ahora>=self.exp:return False
        if (actor,tenant,accion,huella(args),version)!=(self.actor,self.tenant,self.accion,self.args_hash,self.version):return False
        self.usado=True;return True
def demo():
    a=Aprobacion("u1","A","solicitar_revision",huella({"doc":1}),1,60)
    return {"argumentos":a.consumir("u1","A","solicitar_revision",{"doc":2},1,1,True),
            "aprobado":a.consumir("u1","A","solicitar_revision",{"doc":1},1,1,True),
            "repetido":a.consumir("u1","A","solicitar_revision",{"doc":1},1,2,True)}
if __name__=="__main__":print(demo())
