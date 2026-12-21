"""Modelo de checkout/transaction/cleanup. No abre conexión de red."""
from contextlib import contextmanager
from identidad import resolver
class Pool:
    def __init__(self):self.activo=False;self.contexto=None
    @contextmanager
    def transaccion(self,nombre,tenant):
        if self.activo:raise RuntimeError("checkout ocupado")
        a=resolver(nombre,tenant)
        self.activo=True
        try:
            self.contexto=a.tenant
            yield self.contexto
        finally:
            self.contexto=None
            self.activo=False
def ejemplo():
    p=Pool()
    with p.transaccion("ana","A") as a:primero=a
    entre=p.contexto
    with p.transaccion("bea","B") as b:segundo=b
    return {"primero":primero,"entre":entre,"segundo":segundo,"final":p.contexto}
if __name__=="__main__":print(ejemplo())
