"""Modelo de deduplicación vinculado a identidad, acto y hash del contrato."""
import hashlib,json
class Registro:
    def __init__(self):self.ledger={};self.efectos=0
    def ejecutar(self,tenant,actor,accion,clave,cuerpo):
        if accion!="documento:crear":return "DENEGADO",None
        k=(tenant,actor,accion,clave)
        h=hashlib.sha256(json.dumps(cuerpo,sort_keys=True,separators=(",",":")).encode()).digest()
        if k in self.ledger:
            previo,r=self.ledger[k]
            return ("REPETIDO",r) if h==previo else ("CONFLICTO",None)
        self.efectos+=1;self.ledger[k]=(h,self.efectos)
        return "CREADO",self.efectos
def demo():
    r=Registro()
    return {"primero":r.ejecutar("A","u1","documento:crear","k1",{"titulo":"A"}),
            "repetido":r.ejecutar("A","u1","documento:crear","k1",{"titulo":"A"}),
            "conflicto":r.ejecutar("A","u1","documento:crear","k1",{"titulo":"B"}),"efectos":r.efectos}
if __name__=="__main__":print(demo())
