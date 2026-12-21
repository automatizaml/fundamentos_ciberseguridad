"""Modelo de gate inmutable por digest. Scanner/resultado son fixtures, no análisis real."""
from hashlib import sha256
from dataclasses import dataclass
@dataclass(frozen=True)
class Revision:
    digest:str
    scanner:str
    resultado:str
def evaluar(blob,revision,autorizado):
    if autorizado is not True:return "DENEGADO"
    if type(blob) is not bytes or len(blob)>4096:return "RECHAZADO"
    if not isinstance(revision,Revision):return "PENDIENTE"
    if sha256(blob).hexdigest()!=revision.digest:return "ARTEFACTO_DISTINTO"
    if revision.scanner!="scanner-fixture-v1" or revision.resultado!="LIMPIO_MODELO":return "CUARENTENA"
    return "APTO_MODELO"
def ejemplo():
    b=b"texto aula";r=Revision(sha256(b).hexdigest(),"scanner-fixture-v1","LIMPIO_MODELO")
    return {"valido":evaluar(b,r,True),"distinto":evaluar(b"otro",r,True),"sin_revision":evaluar(b,None,True)}
if __name__=="__main__":print(ejemplo())
