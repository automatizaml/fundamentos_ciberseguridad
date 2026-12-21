"""Almacenamiento real en directorio propio temporal; ID generado, nunca nombre del cliente."""
from tempfile import TemporaryDirectory
from pathlib import Path
import os,secrets,hashlib
def guardar(contenido):
    if type(contenido) is not bytes or not 1<=len(contenido)<=4096:raise ValueError("contenido")
    with TemporaryDirectory(prefix="curso19-") as d:
        base=Path(d);nombre=secrets.token_hex(16)+".bin";p=base/nombre
        fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
        with os.fdopen(fd,"wb") as f:f.write(contenido)
        data=p.read_bytes()
        return {"longitud_id":len(nombre),"bytes":len(data),"coincide":data==contenido,
          "sha256":hashlib.sha256(data).hexdigest(),"privado":(p.stat().st_mode&0o777)==0o600,"en_base":p.parent==base}
def ejemplo():return guardar(b"documento de aula")
if __name__=="__main__":print(ejemplo())
