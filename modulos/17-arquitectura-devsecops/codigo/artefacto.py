"""Construcción ZIP real en memoria desde una lista cerrada de fuentes."""
import io,json,hashlib,zipfile
from sast import FUENTE
from sca import LOCK
from sbom import construir,GRAFO
NOMBRES={"app.py","deps.json","sbom.json","README.txt"}
def canonico(d):return json.dumps(d,sort_keys=True,separators=(",",":"),ensure_ascii=True,allow_nan=False).encode("ascii")
def sha(b):return hashlib.sha256(b).hexdigest()
def fuentes():
    return {"app.py":FUENTE.encode(),"deps.json":canonico(LOCK),
            "sbom.json":canonico(construir(LOCK,GRAFO)),"README.txt":b"Artefacto de aula sin despliegue.\n"}
def manifiesto(archivos):
    if set(archivos)!=NOMBRES or any(type(x) is not bytes or len(x)>8192 for x in archivos.values()):raise ValueError("fuentes")
    return {k:sha(v) for k,v in sorted(archivos.items())}
def construir_zip(archivos):
    manifiesto(archivos);b=io.BytesIO()
    with zipfile.ZipFile(b,"w",compression=zipfile.ZIP_STORED) as z:
        for k,v in sorted(archivos.items()):
            i=zipfile.ZipInfo(k,(2000,1,1,0,0,0));i.create_system=3;i.external_attr=0o100644<<16
            z.writestr(i,v)
    return b.getvalue()
def comprobar(blob,esperado):
    if type(blob) is not bytes or len(blob)>65536:return False
    try:
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            info=z.infolist()
            if len(info)!=len(NOMBRES) or {i.filename for i in info}!=NOMBRES:return False
            if any(i.file_size>8192 or i.compress_type!=zipfile.ZIP_STORED for i in info):return False
            real={i.filename:sha(z.read(i)) for i in info}
            return real==esperado
    except (zipfile.BadZipFile,RuntimeError,OSError,ValueError):return False
def ejemplo():
    f=fuentes();z=construir_zip(f)
    return {"sha256":sha(z),"bytes":len(z),"repetible":z==construir_zip(f),"manifiesto":comprobar(z,manifiesto(f))}
if __name__=="__main__":print(ejemplo())
