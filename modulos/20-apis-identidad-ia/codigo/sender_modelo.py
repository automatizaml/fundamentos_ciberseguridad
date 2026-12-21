"""Vínculo de clave y contexto de prueba; NO implementa DPoP ni mTLS."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Contexto:
    thumbprint:str;audiencia:str;exp:int
class Verificador:
    def __init__(self):self.vistos=set()
    def permitir(self,c,clave_verificada,aud,metodo,uri,jti,iat,ahora):
        # Estos atributos llegan de un verificador criptográfico hipotético.
        if c.thumbprint!=clave_verificada or c.audiencia!=aud or ahora>=c.exp or abs(ahora-iat)>10:return False
        if (metodo,uri)!=("GET","https://api.lab.test/documentos") or not isinstance(jti,str) or not jti:return False
        llave=(clave_verificada,jti)
        if llave in self.vistos:return False
        self.vistos.add(llave);return True
def demo():
    c=Contexto("key-1","portal-api",100);v=Verificador()
    def caso(k,j):return v.permitir(c,k,"portal-api","GET","https://api.lab.test/documentos",j,10,10)
    return {"otra_clave":caso("key-2","j1"),"valida":caso("key-1","j1"),"replay":caso("key-1","j1")}
if __name__=="__main__":print(demo())
