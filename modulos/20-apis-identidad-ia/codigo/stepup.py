"""Invariante de reautenticación; atributos provienen de contexto validado."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Contexto:
    sujeto:str
    auth_time:int
    metodos:frozenset[str]
    version:int
def permitir(c, ahora, accion, vigente):
    if c.version!=vigente or ahora<c.auth_time:return False
    if accion=="leer":return True
    if accion=="firmar":return "resistente_phishing" in c.metodos and ahora-c.auth_time<120
    return False
def demo():
    c=Contexto("u1",0,frozenset({"resistente_phishing"}),1)
    return {"leer":permitir(c,130,"leer",1),"firma_fresca":permitir(c,119,"firmar",1),
            "firma_antigua":permitir(c,120,"firmar",1),"baja":permitir(c,1,"firmar",2)}
if __name__=="__main__":print(demo())
