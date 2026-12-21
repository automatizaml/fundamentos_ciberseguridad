"""Firma Ed25519 real de claims cerrados; modelo de federación, NO JWT/OIDC/STS."""
import json
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.exceptions import InvalidSignature
ISS="https://id.aula.invalid"; AUD="deploy-aula"; SUB="repo:aula/proyecto:environment:staging"
def enc(d):return json.dumps(d,sort_keys=True,separators=(",",":")).encode()
def verify(pub,claims,sig,now):
    if set(claims)!={"iss","aud","sub","iat","exp","jti"}:return False
    if (claims["iss"],claims["aud"],claims["sub"])!=(ISS,AUD,SUB):return False
    if any(type(claims[x])!=int for x in ["iat","exp"]) or not claims["iat"]<=now<claims["exp"] or not 0<claims["exp"]-claims["iat"]<=300:return False
    if claims["jti"]!="fixture-1":return False
    try:pub.verify(sig,enc(claims));return True
    except (InvalidSignature,ValueError,TypeError):return False
def fixture():
    key=Ed25519PrivateKey.generate();c={"iss":ISS,"aud":AUD,"sub":SUB,"iat":100,"exp":200,"jti":"fixture-1"}
    return key.public_key(),c,key.sign(enc(c))
def demo():
    p,c,s=fixture()
    return {"vigente":verify(p,c,s,150),"vence":verify(p,c,s,200),"audiencia":verify(p,c|{"aud":"otro"},s,150),"alterado":verify(p,c|{"exp":201},s,150)}
if __name__=="__main__":print(demo())
