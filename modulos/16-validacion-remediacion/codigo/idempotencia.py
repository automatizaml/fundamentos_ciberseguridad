"""Modelo de repetición de una operación por ámbito y contenido."""
import hashlib,json
from entrada import identificador
def resumen(x):
    if type(x) is not dict or set(x)!={"id","accion","version"}:raise ValueError("solicitud")
    identificador(x["id"])
    if x["accion"] not in {"enviar","aprobar","archivar"} or type(x["version"]) is not int or x["version"]<1:raise ValueError("solicitud")
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":")).encode()).hexdigest()
class Libro:
    def __init__(self):self.registros={}
    def consultar(self,tenant,actor,clave,solicitud,autorizado):
        for x in (tenant,actor,clave):identificador(x)
        if autorizado is not True:return "DENEGADO",None
        h=resumen(solicitud);k=(tenant,actor,clave)
        if k not in self.registros:return "NUEVO",None
        viejo,resultado=self.registros[k]
        return ("REPETIR",resultado) if h==viejo else ("CONFLICTO",None)
    def guardar(self,tenant,actor,clave,solicitud,resultado,autorizado):
        if self.consultar(tenant,actor,clave,solicitud,autorizado)!=("NUEVO",None):
            raise ValueError("no es operación nueva autorizada")
        if type(resultado) is not tuple or len(resultado)!=2 or any(type(x) is not int for x in resultado):
            raise ValueError("resultado de aula")
        self.registros[(tenant,actor,clave)]=(resumen(solicitud),resultado)
def ejemplo():
    a=Libro();s={"id":"D-1","accion":"enviar","version":1}
    a.guardar("A","ANA","K-1",s,(200,2),True)
    return [a.consultar("A","ANA","K-1",s,True),a.consultar("B","DANI","K-1",s,True),
            a.consultar("A","ANA","K-1",{**s,"version":2},True)]
if __name__=="__main__":print(ejemplo())
