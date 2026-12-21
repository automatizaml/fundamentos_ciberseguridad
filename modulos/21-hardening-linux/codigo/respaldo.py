"""Backup/restore tar propio en memoria: miembros cerrados y presupuesto."""
import tarfile,io,hashlib,tempfile
from pathlib import Path
DATOS={"config.txt":b"perfil=aula\n","datos.txt":b"registro=ficticio\n"}
def crear():
    b=io.BytesIO()
    with tarfile.open(fileobj=b,mode="w") as t:
        for nombre,data in DATOS.items():
            info=tarfile.TarInfo(nombre);info.size=len(data);info.mode=0o600;info.mtime=0
            t.addfile(info,io.BytesIO(data))
    return b.getvalue()
def restaurar(blob,d):
    if not isinstance(blob,bytes) or len(blob)>20480:return False
    recibidos={}
    try:
        with tarfile.open(fileobj=io.BytesIO(blob),mode="r:") as t:
            for i,info in enumerate(t):
                if i>=2 or not info.isfile() or info.name not in DATOS or info.name in recibidos or info.size>128:return False
                f=t.extractfile(info)
                if f is None:return False
                data=f.read(129)
                if len(data)!=info.size:return False
                recibidos[info.name]=data
    except (tarfile.TarError,OSError):return False
    if recibidos!=DATOS:return False
    # El destino es un directorio privado vacío creado por demo, no una ruta de usuario.
    for n,b in recibidos.items():
        with (Path(d)/n).open("xb") as f:f.write(b)
        (Path(d)/n).chmod(0o600)
    return True
def demo():
    blob=crear()
    with tempfile.TemporaryDirectory() as d:
        ok=restaurar(blob,d)
        iguales=all(hashlib.sha256((Path(d)/k).read_bytes()).digest()==hashlib.sha256(v).digest() for k,v in DATOS.items())
        return {"restore":ok,"archivos":len(list(Path(d).iterdir())),"sha256":iguales,"tar_bytes":len(blob)}
if __name__=="__main__":print(demo())
