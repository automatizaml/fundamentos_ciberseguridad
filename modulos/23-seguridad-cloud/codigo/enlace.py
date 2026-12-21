"""Capability HMAC local de alcance/TTL, no URL ni firma de proveedor."""
import hmac,hashlib,json,secrets
FIELDS={"tenant","object","operation","exp"}
def sign(key,claims):
    if set(claims)!=FIELDS:raise ValueError("perfil")
    return hmac.digest(key,json.dumps(claims,sort_keys=True,separators=(",",":")).encode(),"sha256")
def verify(key,claims,mac,tenant,obj,op,now):
    if set(claims)!=FIELDS or type(claims["exp"])!=int or not now<claims["exp"]:return False
    if (claims["tenant"],claims["object"],claims["operation"])!=(tenant,obj,op):return False
    return hmac.compare_digest(sign(key,claims),mac)
def demo():
    k=secrets.token_bytes(32);c={"tenant":"a","object":"a/doc-1","operation":"get","exp":120};m=sign(k,c)
    return {"valid":verify(k,c,m,"a","a/doc-1","get",119),"expired":verify(k,c,m,"a","a/doc-1","get",120),"otro":verify(k,c,m,"b","a/doc-1","get",119),"bytes":len(m)}
if __name__=="__main__":print(demo())
