"""Inventario y paquete de preservación en memoria; manifiesto firmado y ancla externa."""
from hashlib import sha256
from canon import canonical,frame
from firmas import key,sign,verify
from aula import MENSAJE
from dataclasses import dataclass
def manifest(files):
    if not isinstance(files,dict) or not 1<=len(files)<=32:raise ValueError('archivos')
    names={'documento.bin','firma.der','timestamp.tsr','certificado.pem','informe.json'}
    if set(files)-names or 'documento.bin' not in files:raise ValueError('nombres')
    if any(type(b) is not bytes or len(b)>131072 for b in files.values()):raise ValueError('tamaño')
    return canonical({'schema':'paquete-aula-v1','files':[{ 'name':n,'length':len(b),'sha256':sha256(b).hexdigest()} for n,b in sorted(files.items())]})
@dataclass(frozen=True)
class Archive:
    manifest:bytes
    signature:bytes
def seal(k,files):
    m=manifest(files);return Archive(m,sign(k,'Ed25519',frame(b'archivo/v1',m)))
def check(pub,files,a):
    try:return manifest(files)==a.manifest and verify(pub,'Ed25519',frame(b'archivo/v1',a.manifest),a.signature)
    except ValueError:return False
def demo():
    f={'documento.bin':MENSAJE,'informe.json':b'{"estado":"aula"}'}
    k=key('Ed25519');a=seal(k,f)
    return check(k.public_key(),f,a),check(k.public_key(),{'documento.bin':MENSAJE},a),check(k.public_key(),f|{'documento.bin':b'otro'},a)
if __name__=='__main__':print('paquete, faltante, modificado:',demo())
