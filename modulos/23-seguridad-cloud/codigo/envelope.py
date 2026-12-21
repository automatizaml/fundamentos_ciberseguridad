"""Cifrado de sobre real AES-GCM en memoria; KEK simulada, NO KMS."""
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag
import secrets
def aad(tenant,objectid):return ("aula23|"+tenant+"|"+objectid).encode()
def seal(kek,data,tenant,objectid):
    if tenant not in {"a","b"} or objectid!="doc-1" or len(data)>1024:raise ValueError("fixture")
    dek=AESGCM.generate_key(256);nd=secrets.token_bytes(12);nw=secrets.token_bytes(12);ctx=aad(tenant,objectid)
    return {"n_data":nd,"cipher":AESGCM(dek).encrypt(nd,data,ctx+b"|data"),"n_wrap":nw,"wrapped":AESGCM(kek).encrypt(nw,dek,ctx+b"|key")}
def open_envelope(kek,e,tenant,objectid):
    ctx=aad(tenant,objectid);dek=AESGCM(kek).decrypt(e["n_wrap"],e["wrapped"],ctx+b"|key")
    return AESGCM(dek).decrypt(e["n_data"],e["cipher"],ctx+b"|data")
def rewrap(old,new,e,tenant,objectid):
    ctx=aad(tenant,objectid);dek=AESGCM(old).decrypt(e["n_wrap"],e["wrapped"],ctx+b"|key")
    n=secrets.token_bytes(12)
    return e|{"n_wrap":n,"wrapped":AESGCM(new).encrypt(n,dek,ctx+b"|key")}
def rejected(fn):
    try:fn();return False
    except InvalidTag:return True
def demo():
    k=AESGCM.generate_key(256);n=AESGCM.generate_key(256);d=b"documento ficticio";e=seal(k,d,"a","doc-1");r=rewrap(k,n,e,"a","doc-1")
    return {"roundtrip":open_envelope(k,e,"a","doc-1")==d,"tenant_rechazado":rejected(lambda:open_envelope(k,e,"b","doc-1")),"rewrap":open_envelope(n,r,"a","doc-1")==d,"cipher_igual":e["cipher"]==r["cipher"],"old_rechazado":rejected(lambda:open_envelope(k,r,"a","doc-1"))}
if __name__=="__main__":print(demo())
