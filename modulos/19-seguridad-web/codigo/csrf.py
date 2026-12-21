"""Token sincronizador de aula, aleatorio y vinculado a sesión de fixture."""
import secrets,hmac
class Tokens:
    def __init__(self):self._tokens={}
    def emitir(self,sesion):
        if sesion not in ("sesion-A","sesion-B"):raise ValueError("sesión")
        t=secrets.token_urlsafe(32);self._tokens[sesion]=t;return t
    def verificar(self,sesion,t):
        esperado=self._tokens.get(sesion) if isinstance(sesion,str) else None
        return (esperado is not None and isinstance(t,str) and t.isascii() and len(t)==len(esperado) and hmac.compare_digest(t,esperado))
    def revocar(self,sesion):
        if isinstance(sesion,str):self._tokens.pop(sesion,None)
def ejemplo():
    v=Tokens();a=v.emitir("sesion-A");v.emitir("sesion-B")
    r={"propio":v.verificar("sesion-A",a),"otra":v.verificar("sesion-B",a),"ausente":v.verificar("sesion-A",None)}
    v.revocar("sesion-A");r["revocado"]=v.verificar("sesion-A",a);return r
if __name__=="__main__":print(ejemplo())
