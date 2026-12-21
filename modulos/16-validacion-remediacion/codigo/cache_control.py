"""Caché de metadatos en memoria: autorización fresca antes de servir."""
from permisos import permitido
class Cache:
    def __init__(self):self.d={}
    def clave(self,s,r,version,politica):
        return s.tenant,s.id,s.rol,r.id,r.estado,version,politica
    def poner(self,s,r,version,politica,titulo):
        if not permitido(s,r,"leer"):return False
        self.d[self.clave(s,r,version,politica)]=titulo
        return True
    def obtener(self,s,r,version,politica):
        if not permitido(s,r,"leer"):return None
        return self.d.get(self.clave(s,r,version,politica))
    def invalidar(self,tenant,id):
        ks=[k for k in self.d if k[0]==tenant and k[3]==id]
        for k in ks:del self.d[k]
        return len(ks)
def ejemplo():
    from permisos import Recurso,sujetos
    s=sujetos();r=Recurso("D-1","A","ANA","aprobado");c=Cache()
    c.poner(s["ANA"],r,2,"p1","Informe A")
    return {"propio":c.obtener(s["ANA"],r,2,"p1"),"otro_tenant":c.obtener(s["DANI"],r,2,"p1"),
            "nueva_version":c.obtener(s["ANA"],r,3,"p1"),"invalidado":c.invalidar("A","D-1")}
if __name__=="__main__":print(ejemplo())
