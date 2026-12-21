"""Restore de volumen propio sobre destino privado, contrato de dos miembros exactos."""
import tempfile,io,tarfile
from pathlib import Path
from oci import tar_bytes,digest
FILES={"base.txt":b"db-fixture","estado.txt":b"docs-fixture"}
def restore(blob,dest):
    if len(blob)>20480:return False
    received={}
    try:
        with tarfile.open(fileobj=io.BytesIO(blob),mode="r:") as t:
            for i,m in enumerate(t):
                if i>=2 or not m.isfile() or m.name not in FILES or m.name in received or m.size>128:return False
                f=t.extractfile(m);b=f.read(129)
                if len(b)!=m.size:return False
                received[m.name]=b
    except (tarfile.TarError,OSError):return False
    if received!=FILES or any(dest.iterdir()):return False
    for k,v in received.items():
        with (dest/k).open("xb") as f:f.write(v)
        (dest/k).chmod(0o600)
    return True
def demo():
    b=tar_bytes(FILES)
    with tempfile.TemporaryDirectory() as t:
        d=Path(t);ok=restore(b,d)
        return {"restore":ok,"hashes":all(digest((d/k).read_bytes())==digest(v) for k,v in FILES.items()),"miembros":len(list(d.iterdir())),"segunda_rechazada":not restore(b,d)}
if __name__=="__main__":print(demo())
