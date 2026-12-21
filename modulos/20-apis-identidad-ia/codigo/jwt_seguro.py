"""Validación JWT RS256 real con PyJWT. Claves efímeras, tokens no impresos."""
import time, secrets, jwt
from cryptography.hazmat.primitives.asymmetric import rsa
ISS="https://id.lab.test"; AUD="portal-api"
class Emisor:
    def __init__(self):
        self._priv=rsa.generate_private_key(public_exponent=65537,key_size=2048)
        self.kid="aula-1"
    @property
    def claves(self):return {self.kid:self._priv.public_key()}
    def emitir(self, sujeto="u1", tenant="A", scopes="doc:read", **extras):
        ahora=int(time.time())
        claims={"iss":ISS,"aud":AUD,"sub":sujeto,"tenant":tenant,"scope":scopes,
                "iat":ahora,"nbf":ahora,"exp":ahora+120,"jti":secrets.token_urlsafe(16),"ver":1}
        claims.update(extras)
        return jwt.encode(claims,self._priv,algorithm="RS256",headers={"kid":self.kid,"typ":"at+jwt"})
def validar(token, claves, audiencia=AUD):
    if not isinstance(token,str) or len(token)>4096:return None
    try:
        h=jwt.get_unverified_header(token)
        if h.get("alg")!="RS256" or h.get("typ")!="at+jwt" or not isinstance(h.get("kid"),str) or h.get("crit"):return None
        k=claves.get(h["kid"])
        if k is None:return None
        c=jwt.decode(token,k,algorithms=["RS256"],audience=audiencia,issuer=ISS,
            options={"require":["iss","aud","sub","tenant","scope","iat","nbf","exp","jti","ver"],"strict_aud":True})
        if any(not isinstance(c[x],str) or not c[x] for x in ("sub","tenant","scope","jti")):return None
        if any(type(c[x]) is not int for x in ("iat","nbf","exp","ver")):return None
        if not c["iat"]<=c["nbf"]<c["exp"] or c["exp"]-c["iat"]>120:return None
        if c["tenant"] not in {"A","B"} or c["ver"]!=1:return None
        return c
    except (jwt.PyJWTError,TypeError,ValueError,KeyError):return None
def demo():
    e=Emisor()
    return {"valido":validar(e.emitir(),e.claves) is not None,
            "audiencia_otra":validar(e.emitir(aud="otro"),e.claves) is None,
            "clave_desconocida":validar(e.emitir(),{}) is None,
            "formato":validar("fixture",e.claves) is None}
if __name__=="__main__":print(demo())
