"""Oráculo declarativo que comprueba estado, respuesta y evidencia."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Resultado:
    estado:int
    cambios:int
    eventos:int
    campos:frozenset

@dataclass(frozen=True)
class Contrato:
    id:str
    estado:int
    cambios:int
    eventos:int
    campos:frozenset

def evaluar(c,r):
    if r is None:return {"id":c.id,"veredicto":"NO_EJECUTADO","fallos":["sin resultado"]}
    fallos=[]
    for k in ("estado","cambios","eventos","campos"):
        if getattr(c,k)!=getattr(r,k):fallos.append(k)
    return {"id":c.id,"veredicto":"FALLA" if fallos else "PASA","fallos":fallos}

def ejemplo():
    c=Contrato("denegacion",404,0,1,frozenset({"error"}))
    return [evaluar(c,Resultado(404,0,1,frozenset({"error"}))),
            evaluar(c,Resultado(404,1,1,frozenset({"error"}))),evaluar(c,None)]
if __name__=="__main__":print(ejemplo())
