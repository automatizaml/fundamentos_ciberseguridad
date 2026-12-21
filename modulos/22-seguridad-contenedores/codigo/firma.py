"""Ed25519 real, clave efímera en memoria, sobre de aula (NO Cosign)."""
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.exceptions import InvalidSignature
from oci import serial,digest
def verify(pub,statement,sig,expected_digest,expected_builder):
    if statement.get("subject")!=expected_digest or statement.get("builder")!=expected_builder:return False
    try:pub.verify(sig,serial(statement));return True
    except (InvalidSignature,ValueError,TypeError):return False
def demo():
    key=Ed25519PrivateKey.generate();pub=key.public_key()
    d=digest(b"artefacto aula")
    st={"subject":d,"builder":"builder-aula","commit":"a"*40}
    sig=key.sign(serial(st))
    return {"firma_valida":verify(pub,st,sig,d,"builder-aula"),"otro_subject":verify(pub,st,sig,digest(b"otro"),"builder-aula"),"alterado":verify(pub,st|{"commit":"b"*40},sig,d,"builder-aula"),"bytes":len(sig)}
if __name__=="__main__":print(demo())
