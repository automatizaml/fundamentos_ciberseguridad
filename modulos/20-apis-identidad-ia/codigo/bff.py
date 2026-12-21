"""Modelo de contrato BFF: sesión opaca + token CSRF de contexto."""
import hmac,secrets
from sesion import Sesiones
ORIGEN="https://portal.lab.test"
class BFF:
    def __init__(self):self.s=Sesiones();self.csrf={}
    def abrir(self,actor,ahora,version):
        raw=self.s.crear(actor,ahora,version); token=secrets.token_urlsafe(32)
        from sesion import huella
        self.csrf[huella(raw)]=token
        return raw,token
    def mutar(self,cookie,token,origen,ahora,version):
        from sesion import huella
        if not isinstance(token,str) or not token.isascii() or not isinstance(cookie,str) or len(cookie)>128 or origen!=ORIGEN:return False
        esperado=self.csrf.get(huella(cookie))
        # Sólo comprobar la sesión y extender idle después de comprobar intención.
        return bool(esperado and hmac.compare_digest(token,esperado) and self.s.ver(cookie,ahora,version))
def demo():
    a=BFF();s,c=a.abrir("u1",0,1)
    return {"correcto":a.mutar(s,c,ORIGEN,1,1),"sin_csrf":a.mutar(s,"",ORIGEN,2,1),
            "origen":a.mutar(s,c,"https://otro.lab.test",2,1),"version":a.mutar(s,c,ORIGEN,2,2)}
if __name__=="__main__":print(demo())
