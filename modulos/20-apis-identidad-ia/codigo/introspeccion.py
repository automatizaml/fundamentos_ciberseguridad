"""Respuesta de introspección opaca de modelo; no endpoint ni tokens reales."""
from dataclasses import dataclass
@dataclass
class Ficha:
    audiencia:str; sujeto:str; cliente:str; exp:int; revocada:bool=False
def introspectar(ficha,recurso,autenticado,ahora):
    if not autenticado or ficha is None or ficha.revocada or ficha.exp<=ahora or ficha.audiencia!=recurso:
        return {"active":False}
    return {"active":True,"sub":ficha.sujeto,"aud":ficha.audiencia,"client_id":ficha.cliente,"exp":ficha.exp}
def demo():
    f=Ficha("portal-api","u1","portal",100)
    return {"valida":introspectar(f,"portal-api",True,99),"otro":introspectar(f,"rag",True,99),
            "expirada":introspectar(f,"portal-api",True,100),"sin_auth":introspectar(f,"portal-api",False,99)}
if __name__=="__main__":print(demo())
