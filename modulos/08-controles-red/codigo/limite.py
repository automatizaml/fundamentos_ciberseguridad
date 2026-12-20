"""Token bucket determinista en memoria, tiempo entero, capacidad acotada.
No genera peticiones ni corresponde a un algoritmo distribuido.
"""
class Limite:
    def __init__(self,reloj,capacidad=5,tasa=1,max_claves=8,retencion=60):
        if any(type(x) is not int or x<=0 for x in (capacidad,tasa,max_claves,retencion)):
            raise ValueError("límites")
        # No retirar una clave hasta poder recuperar todos sus tokens.
        if retencion*tasa<capacidad:
            raise ValueError("retención")
        self.reloj=reloj; self.capacidad=capacidad;self.tasa=tasa
        self.max_claves=max_claves;self.retencion=retencion
        self.tabla={};self.ultimo=None

    def permitir(self,clave,costo=1):
        if not isinstance(clave,str) or not 1<=len(clave)<=64 or type(costo) is not int or not 1<=costo<=self.capacidad:
            raise ValueError("clave/costo")
        t=self.reloj()
        if type(t) is not int or t<0 or (self.ultimo is not None and t<self.ultimo):
            raise ValueError("reloj")
        self.ultimo=t
        self.tabla={k:v for k,v in self.tabla.items() if t-v[1]<self.retencion}
        if clave not in self.tabla and len(self.tabla)>=self.max_claves:
            return {"permitido":False,"motivo":"capacidad"}
        n,anterior=self.tabla.get(clave,(self.capacidad,t))
        n=min(self.capacidad,n+(t-anterior)*self.tasa)
        ok=n>=costo
        if ok: n-=costo
        self.tabla[clave]=(n,t)
        return {"permitido":ok,"tokens":n,"motivo":"ok" if ok else "limite"}


if __name__=="__main__":
    t=[0]; l=Limite(lambda:t[0],capacidad=3,tasa=1)
    print([l.permitir("tenant-a") for _ in range(4)])
    t[0]=2; print(l.permitir("tenant-a",2))
