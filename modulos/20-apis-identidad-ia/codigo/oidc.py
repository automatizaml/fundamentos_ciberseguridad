"""Contrato ID token: firma real, tipo y audiencia distintos de access token."""
import jwt,time,secrets,hmac
from jwt_seguro import Emisor,ISS

def emitir_id(e,nonce,**extra):
    t=int(time.time());c={"iss":ISS,"aud":"portal-client","sub":"u1","iat":t,"exp":t+60,
                         "nonce":nonce,"auth_time":t};c.update(extra)
    return jwt.encode(c,e._priv,algorithm="RS256",headers={"kid":e.kid,"typ":"JWT"})

def validar_id(token,claves,nonce):
    if not isinstance(token,str) or len(token)>4096:return None
    try:
        h=jwt.get_unverified_header(token)
        if h.get("alg")!="RS256" or h.get("typ")!="JWT" or h.get("crit") or not isinstance(h.get("kid"),str):return None
        key=claves.get(h["kid"])
        if key is None:return None
        c=jwt.decode(token,key,algorithms=["RS256"],audience="portal-client",issuer=ISS,
          options={"require":["iss","aud","sub","iat","exp","nonce","auth_time"],"strict_aud":True})
        if not isinstance(c["nonce"],str) or not isinstance(nonce,str) or not c["nonce"].isascii() or not nonce.isascii():return None
        if not isinstance(c["sub"],str) or not c["sub"] or not hmac.compare_digest(c["nonce"],nonce):return None
        if any(type(c[k]) is not int for k in ("iat","exp","auth_time")):return None
        if not c["auth_time"]<=c["iat"]<c["exp"] or c["exp"]-c["iat"]>120:return None
        return c
    except (jwt.PyJWTError,ValueError,TypeError,KeyError):return None
def demo():
    e=Emisor();n=secrets.token_urlsafe(32)
    return {"id_valido":validar_id(emitir_id(e,n),e.claves,n) is not None,
            "nonce_otro":validar_id(emitir_id(e,n),e.claves,"otro") is None,
            "access_no_id":validar_id(e.emitir(),e.claves,n) is None}
if __name__=="__main__":print(demo())
