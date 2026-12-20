"""Caché de registros sintéticos con reloj inyectado; no consulta DNS."""
import math

class Cache:
    def __init__(self, reloj, capacidad=16):
        if type(capacidad) is not int or not 1<=capacidad<=128:
            raise ValueError("capacidad inválida")
        self.reloj=reloj; self.capacidad=capacidad; self.datos={}
    def guardar(self, clave, valor, ttl):
        if type(ttl) is not int or not 0<=ttl<=86400:
            raise ValueError("TTL fuera del modelo")
        ahora=self.reloj()
        self.datos={k:v for k,v in self.datos.items() if v[1]>ahora and k!=clave}
        if ttl==0: return
        if len(self.datos)>=self.capacidad:
            del self.datos[min(self.datos,key=lambda k:self.datos[k][1])]
        self.datos[clave]=(valor,ahora+ttl)
    def consultar(self,clave):
        if clave not in self.datos: return None
        valor,vence=self.datos[clave]; resta=vence-self.reloj()
        if resta<=0:
            del self.datos[clave]; return None
        return valor, math.floor(resta)


if __name__=="__main__":
    t=[0]; c=Cache(lambda:t[0]); k=("portal.sad.example.",1,1)
    c.guardar(k,"192.0.2.10",300)
    for s in (0,120,299,300):
        t[0]=s;print(s,c.consultar(k))
