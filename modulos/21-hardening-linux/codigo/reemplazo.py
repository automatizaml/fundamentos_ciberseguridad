"""Escritura y rename atómicos locales; fd fsync y dir fsync en Linux."""
import os,tempfile,hashlib
from pathlib import Path
def publicar(d,datos,abortar=False):
    fd,tmp=tempfile.mkstemp(dir=d,prefix=".nuevo-")
    try:
        with os.fdopen(fd,"wb") as f:
            f.write(datos);f.flush();os.fsync(f.fileno())
        if abortar:return False
        os.replace(tmp,Path(d)/"estado")
        df=os.open(d,os.O_RDONLY|os.O_DIRECTORY)
        try:os.fsync(df)
        finally:os.close(df)
        return True
    finally:
        if os.path.exists(tmp):os.unlink(tmp)
def demo():
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"estado";p.write_bytes(b"anterior")
        abortar=publicar(d,b"nuevo",True);intacto=p.read_bytes()==b"anterior"
        ok=publicar(d,b"nuevo")
        return {"aborto":abortar,"intacto":intacto,"publicado":ok,
                "contenido":p.read_text(),"sha256_ok":hashlib.sha256(p.read_bytes()).digest()==hashlib.sha256(b"nuevo").digest(),
                "temporales":len(list(Path(d).glob(".nuevo-*")))}
if __name__=="__main__":print(demo())
