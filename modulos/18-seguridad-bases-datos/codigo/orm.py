"""Contrato de repositorio, análogo al uso de ORM; no instala ORM ni acepta SQL libre."""
from identidad import autorizado,resolver
from modelo import preparar
class Repositorio:
    def __init__(self,c):self.c=c
    def obtener(self,actor,id):
        if type(id) is not int or id<1:raise ValueError("id")
        if not autorizado(actor,"leer",getattr(actor,"tenant",None)):raise PermissionError("rol")
        row=self.c.execute("SELECT id,titulo,estado FROM documento WHERE tenant=? AND id=?",(actor.tenant,id)).fetchone()
        return None if row is None else dict(zip(("id","titulo","estado"),row))
def ejemplo():
    c=preparar()
    try:
        r=Repositorio(c);a=resolver("ana","A")
        return {"A1":r.obtener(a,1),"A4":r.obtener(a,4),"B1":r.obtener(resolver("bea","B"),1)}
    finally:c.close()
if __name__=="__main__":print(ejemplo())
