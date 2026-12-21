"""PKCE S256 real y vínculo de transacción OAuth ficticia. No AS/IdP."""
import hashlib,base64,secrets,hmac,re
from dataclasses import dataclass
def s256(verifier):
    if not isinstance(verifier,str) or not re.fullmatch(r"[A-Za-z0-9._~-]{43,128}",verifier):raise ValueError("verifier")
    return base64.urlsafe_b64encode(hashlib.sha256(verifier.encode("ascii")).digest()).rstrip(b"=").decode()
@dataclass
class Flujo:
    cliente:str="portal"
    redirect:str="https://portal.lab.test/retorno"
    issuer:str="https://id.lab.test"
    def __post_init__(self):
        self.estado=secrets.token_urlsafe(32);self.nonce=secrets.token_urlsafe(32)
        self.verifier=secrets.token_urlsafe(32);self.challenge=s256(self.verifier);self.usado=False
    def callback(self, estado, issuer, redirect):
        if self.usado or (issuer,redirect)!=(self.issuer,self.redirect) or not isinstance(estado,str) or not estado.isascii():return False
        if not hmac.compare_digest(estado,self.estado):return False
        self.usado=True;return True
    def comprobar_verifier(self, valor):
        try:return hmac.compare_digest(s256(valor),self.challenge)
        except ValueError:return False
def demo():
    f=Flujo()
    return {"challenge_len":len(f.challenge),"verifier":f.comprobar_verifier(f.verifier),
            "otro":f.comprobar_verifier("a"*43),"estado":f.callback("otro",f.issuer,f.redirect),
            "permitido":f.callback(f.estado,f.issuer,f.redirect),"replay":f.callback(f.estado,f.issuer,f.redirect)}
if __name__=="__main__":print(demo())
