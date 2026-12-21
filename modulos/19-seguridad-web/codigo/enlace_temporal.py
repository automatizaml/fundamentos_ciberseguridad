"""Capacidad HMAC de aula, en memoria, sin enlace HTTP ni credenciales efectivas."""
import secrets,hmac,hashlib,json
from acceso import obtener
class Capacidades:
    def __init__(self):self._key=secrets.token_bytes(32);self._usadas=set()
    def _mac(self,p):return hmac.new(self._key,json.dumps(p,separators=(",",":"),sort_keys=True).encode(),hashlib.sha256).hexdigest()
    def emitir(self,sujeto,tenant,id,now):
        if type(now) is not int or now<0 or obtener(sujeto,tenant,id,"leer") is None:raise ValueError("contrato")
        p={"sujeto":sujeto,"tenant":tenant,"id":id,"iat":now,"exp":now+30,"nonce":secrets.token_hex(16),"accion":"leer"}
        return p,self._mac(p)
    def consumir(self,p,firma,sujeto,now):
        if type(p) is not dict or set(p)!={"sujeto","tenant","id","iat","exp","nonce","accion"} or not isinstance(firma,str) or not firma.isascii() or len(firma)!=64:return False
        if any(not isinstance(p[k],str) for k in ("sujeto","tenant","nonce","accion")) or type(p["id"]) is not int or type(p["iat"]) is not int or type(p["exp"]) is not int:return False
        if len(p["sujeto"])>16 or len(p["tenant"])!=1 or len(p["accion"])>16 or len(p["nonce"])!=32 or any(x not in "0123456789abcdef" for x in p["nonce"]):return False
        if p["iat"]<0 or p["exp"]!=p["iat"]+30 or p["id"]<1:return False
        if type(now) is not int or now<0 or not hmac.compare_digest(self._mac(p),firma):return False
        if p["sujeto"]!=sujeto or p["accion"]!="leer" or not p["iat"]<=now<p["exp"] or p["nonce"] in self._usadas:return False
        if obtener(sujeto,p["tenant"],p["id"],"leer") is None:return False
        self._usadas.add(p["nonce"]);return True
def ejemplo():
    c=Capacidades();p,m=c.emitir("ana","A",1,100)
    return {"otro":c.consumir(p,m,"bea",101),"propio":c.consumir(p,m,"ana",101),"repetido":c.consumir(p,m,"ana",102)}
if __name__=="__main__":print(ejemplo())
