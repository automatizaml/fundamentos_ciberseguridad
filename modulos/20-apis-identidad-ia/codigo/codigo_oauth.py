"""Contrato de canje de código con PKCE; sólo estado local y transacción única."""
import secrets,hashlib
from dataclasses import dataclass
from pkce import s256
@dataclass
class Codigo:
    cliente:str
    redirect:str
    challenge:str
    exp:int
    usado:bool=False
class Emisor:
    def __init__(self):self.reg={}
    def emitir(self,cliente,redirect,challenge,ahora):
        raw=secrets.token_urlsafe(32);self.reg[hashlib.sha256(raw.encode()).digest()]=Codigo(cliente,redirect,challenge,ahora+60);return raw
    def canjear(self,raw,cliente,redirect,verifier,ahora):
        if not isinstance(raw,str) or len(raw)>128:return False
        c=self.reg.get(hashlib.sha256(raw.encode()).digest())
        if not c or c.usado or ahora>=c.exp or (c.cliente,c.redirect)!=(cliente,redirect):return False
        try:ok=s256(verifier)==c.challenge
        except ValueError:return False
        if not ok:return False
        c.usado=True;return True
def demo():
    from pkce import Flujo
    f=Flujo();e=Emisor();c=e.emitir(f.cliente,f.redirect,f.challenge,0)
    return {"cliente_erroneo":e.canjear(c,"otro",f.redirect,f.verifier,1),
            "canje":e.canjear(c,f.cliente,f.redirect,f.verifier,1),
            "replay":e.canjear(c,f.cliente,f.redirect,f.verifier,2)}
if __name__=="__main__":print(demo())
