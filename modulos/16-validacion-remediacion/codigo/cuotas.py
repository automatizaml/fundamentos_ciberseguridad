"""Presupuesto por tenant y operación, reloj lógico fijo de aula."""
class Presupuesto:
    def __init__(self,limite,ventana):
        if type(limite) is not int or type(ventana) is not int or limite<1 or ventana<1:raise ValueError("parámetro")
        self.limite=limite;self.ventana=ventana;self.d={};self.ultimo=-1
    def consumir(self,tenant,ahora,costo=1):
        if not tenant or type(ahora) is not int or ahora<0 or ahora<self.ultimo:
            raise ValueError("reloj o tenant")
        if type(costo) is not int or not 1<=costo<=self.limite:raise ValueError("costo")
        self.ultimo=ahora
        periodo=ahora//self.ventana
        p,n=self.d.get(tenant,(periodo,0))
        if p!=periodo:n=0
        if n+costo>self.limite:return False,self.limite-n
        self.d[tenant]=(periodo,n+costo)
        return True,self.limite-n-costo
def ejemplo():
    p=Presupuesto(3,10)
    return [p.consumir("A",0,2),p.consumir("A",1,2),p.consumir("B",1,2),p.consumir("A",10,2)]
if __name__=="__main__":print(ejemplo())
