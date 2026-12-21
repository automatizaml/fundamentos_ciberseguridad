"""Caché de DTO local con ámbito y revisión, reautoriza cada lectura."""
from acceso import obtener,dto
class Cache:
    def __init__(self):self._datos={}
    def leer(self,sujeto,tenant,id,revision):
        if type(revision) is not int or revision<1:raise ValueError("revisión")
        d=obtener(sujeto,tenant,id,"leer")
        if d is None:return None
        key=(sujeto,tenant,id,revision)
        if key not in self._datos:self._datos[key]=dto(d)
        return self._datos[key].copy()
    def invalidar(self,sujeto):
        for k in list(self._datos):
            if k[0]==sujeto:del self._datos[k]
    def cantidad(self):return len(self._datos)
def ejemplo():
    c=Cache();a=c.leer("ana","A",1,1);b=c.leer("bea","B",1,1);otro=c.leer("ana","B",1,1);c.invalidar("ana")
    return {"a":a,"b":b,"otro":otro,"restantes":c.cantidad()}
if __name__=="__main__":print(ejemplo())
